"""
Fine-tuning script for Kerala Police FIR Classification Model
This script fine-tunes a multilingual BERT model on your labeled FIR dataset.
"""

import json
import os
import logging
from typing import Dict, List, Any
from datasets import Dataset, load_metric
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    DataCollatorWithPadding
)
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import torch

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crime types (should match the ones in main.py)
CRIME_TYPES = [
    "theft",
    "assault", 
    "cybercrime",
    "fraud",
    "drug_offense",
    "traffic_violation",
    "domestic_violence",
    "property_damage",
    "harassment",
    "other"
]

# Create label to id mapping
label2id = {label: idx for idx, label in enumerate(CRIME_TYPES)}
id2label = {idx: label for label, idx in label2id.items()}

class FIRClassifierTrainer:
    def __init__(
        self,
        model_name: str = "bert-base-multilingual-cased",
        output_dir: str = "./fir_classifier_model",
        max_length: int = 512
    ):
        self.model_name = model_name
        self.output_dir = output_dir
        self.max_length = max_length
        self.tokenizer = None
        self.model = None
        self.trainer = None
        
    def load_data(self, data_path: str) -> Dataset:
        """Load and prepare the FIR dataset"""
        logger.info(f"Loading dataset from {data_path}")
        
        with open(data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Validate data format
        for item in data:
            if 'text' not in item or 'label' not in item:
                raise ValueError("Each data item must have 'text' and 'label' fields")
            if item['label'] not in CRIME_TYPES:
                raise ValueError(f"Invalid label '{item['label']}'. Must be one of {CRIME_TYPES}")
        
        # Convert labels to ids
        for item in data:
            item['label'] = label2id[item['label']]
        
        # Split into train and validation sets
        train_data, val_data = train_test_split(
            data, 
            test_size=0.2, 
            random_state=42,
            stratify=[item['label'] for item in data]
        )
        
        logger.info(f"Dataset loaded: {len(train_data)} training, {len(val_data)} validation samples")
        
        # Create HuggingFace datasets
        train_dataset = Dataset.from_list(train_data)
        val_dataset = Dataset.from_list(val_data)
        
        return train_dataset, val_dataset
    
    def setup_tokenizer(self):
        """Initialize the tokenizer"""
        logger.info(f"Loading tokenizer: {self.model_name}")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        
        # Add padding token if not present
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
    
    def setup_model(self):
        """Initialize the model"""
        logger.info(f"Loading model: {self.model_name}")
        self.model = AutoModelForSequenceClassification.from_pretrained(
            self.model_name,
            num_labels=len(CRIME_TYPES),
            id2label=id2label,
            label2id=label2id,
            problem_type="single_label_classification"
        )
    
    def tokenize_function(self, examples: Dict[str, List[Any]]) -> Dict[str, List[Any]]:
        """Tokenize the input texts"""
        return self.tokenizer(
            examples["text"],
            padding="max_length",
            truncation=True,
            max_length=self.max_length,
            return_tensors="pt"
        )
    
    def compute_metrics(self, eval_pred):
        """Compute evaluation metrics"""
        predictions, labels = eval_pred
        predictions = np.argmax(predictions, axis=1)
        
        # Calculate accuracy
        accuracy = (predictions == labels).astype(np.float32).mean().item()
        
        # Calculate per-class metrics
        report = classification_report(
            labels, 
            predictions, 
            target_names=CRIME_TYPES, 
            output_dict=True
        )
        
        # Calculate macro and weighted F1
        macro_f1 = report['macro avg']['f1-score']
        weighted_f1 = report['weighted avg']['f1-score']
        
        return {
            'accuracy': accuracy,
            'macro_f1': macro_f1,
            'weighted_f1': weighted_f1,
            **{f"{crime_type}_f1": report[crime_type]['f1-score'] 
               for crime_type in CRIME_TYPES if crime_type in report}
        }
    
    def train(
        self,
        train_dataset: Dataset,
        val_dataset: Dataset,
        num_epochs: int = 3,
        batch_size: int = 8,
        learning_rate: float = 2e-5,
        warmup_steps: int = 500,
        weight_decay: float = 0.01
    ):
        """Train the model"""
        logger.info("Starting model training...")
        
        # Tokenize datasets
        tokenized_train = train_dataset.map(
            self.tokenize_function, 
            batched=True, 
            remove_columns=train_dataset.column_names
        )
        tokenized_val = val_dataset.map(
            self.tokenize_function, 
            batched=True, 
            remove_columns=val_dataset.column_names
        )
        
        # Setup training arguments
        training_args = TrainingArguments(
            output_dir=self.output_dir,
            num_train_epochs=num_epochs,
            per_device_train_batch_size=batch_size,
            per_device_eval_batch_size=batch_size,
            learning_rate=learning_rate,
            warmup_steps=warmup_steps,
            weight_decay=weight_decay,
            logging_dir=f"{self.output_dir}/logs",
            logging_steps=10,
            evaluation_strategy="epoch",
            save_strategy="epoch",
            load_best_model_at_end=True,
            metric_for_best_model="weighted_f1",
            greater_is_better=True,
            save_total_limit=3,
            dataloader_num_workers=4,
            remove_unused_columns=False,
        )
        
        # Setup data collator
        data_collator = DataCollatorWithPadding(tokenizer=self.tokenizer)
        
        # Initialize trainer
        self.trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=tokenized_train,
            eval_dataset=tokenized_val,
            tokenizer=self.tokenizer,
            data_collator=data_collator,
            compute_metrics=self.compute_metrics,
        )
        
        # Start training
        logger.info("Training started...")
        train_result = self.trainer.train()
        
        # Save the model
        self.trainer.save_model()
        self.tokenizer.save_pretrained(self.output_dir)
        
        # Log training results
        logger.info(f"Training completed. Results: {train_result}")
        
        return train_result
    
    def evaluate(self, test_dataset: Dataset = None):
        """Evaluate the trained model"""
        if self.trainer is None:
            raise ValueError("Model must be trained before evaluation")
        
        if test_dataset is None:
            # Evaluate on validation set
            results = self.trainer.evaluate()
        else:
            # Tokenize test dataset
            tokenized_test = test_dataset.map(
                self.tokenize_function, 
                batched=True, 
                remove_columns=test_dataset.column_names
            )
            results = self.trainer.evaluate(tokenized_test)
        
        logger.info(f"Evaluation results: {results}")
        return results

def main():
    """Main training function"""
    # Configuration
    config = {
        "data_path": "fir_dataset.json",  # Your labeled dataset
        "model_name": "bert-base-multilingual-cased",
        "output_dir": "./fir_classifier_model",
        "num_epochs": 3,
        "batch_size": 8,
        "learning_rate": 2e-5,
        "max_length": 512
    }
    
    # Initialize trainer
    trainer = FIRClassifierTrainer(
        model_name=config["model_name"],
        output_dir=config["output_dir"],
        max_length=config["max_length"]
    )
    
    try:
        # Load data
        train_dataset, val_dataset = trainer.load_data(config["data_path"])
        
        # Setup model and tokenizer
        trainer.setup_tokenizer()
        trainer.setup_model()
        
        # Train the model
        train_result = trainer.train(
            train_dataset=train_dataset,
            val_dataset=val_dataset,
            num_epochs=config["num_epochs"],
            batch_size=config["batch_size"],
            learning_rate=config["learning_rate"]
        )
        
        # Evaluate the model
        evaluation_results = trainer.evaluate()
        
        logger.info("Training completed successfully!")
        logger.info(f"Model saved to: {config['output_dir']}")
        
        # Print final metrics
        print("\n" + "="*50)
        print("TRAINING COMPLETED")
        print("="*50)
        print(f"Final Accuracy: {evaluation_results.get('eval_accuracy', 'N/A'):.4f}")
        print(f"Final Weighted F1: {evaluation_results.get('eval_weighted_f1', 'N/A'):.4f}")
        print(f"Final Macro F1: {evaluation_results.get('eval_macro_f1', 'N/A'):.4f}")
        print("="*50)
        
    except Exception as e:
        logger.error(f"Training failed: {str(e)}")
        raise

if __name__ == "__main__":
    main() 