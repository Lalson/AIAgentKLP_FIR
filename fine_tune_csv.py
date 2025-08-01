"""
Fine-tuning script for Kerala Police FIR Classification Model with CSV data
This script fine-tunes a multilingual BERT model on your labeled FIR dataset in CSV format.
"""

import json
import os
import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
from datasets import Dataset
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer,
    DataCollatorWithPadding
)
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import torch
import argparse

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
        
    def load_csv_data(self, csv_path: str, text_column: str = "text", label_column: str = "label") -> Dataset:
        """Load and prepare the FIR dataset from CSV"""
        logger.info(f"Loading dataset from {csv_path}")
        
        # Read CSV file
        try:
            df = pd.read_csv(csv_path)
            logger.info(f"CSV loaded successfully. Shape: {df.shape}")
            logger.info(f"Columns: {list(df.columns)}")
        except Exception as e:
            raise ValueError(f"Error reading CSV file: {str(e)}")
        
        # Validate required columns
        if text_column not in df.columns:
            raise ValueError(f"Text column '{text_column}' not found in CSV. Available columns: {list(df.columns)}")
        if label_column not in df.columns:
            raise ValueError(f"Label column '{label_column}' not found in CSV. Available columns: {list(df.columns)}")
        
        # Clean the data
        df = df.dropna(subset=[text_column, label_column])
        df = df[df[text_column].str.strip() != '']
        
        logger.info(f"After cleaning: {len(df)} samples")
        
        # Validate labels
        invalid_labels = df[~df[label_column].isin(CRIME_TYPES)][label_column].unique()
        if len(invalid_labels) > 0:
            logger.warning(f"Invalid labels found: {invalid_labels}")
            logger.warning(f"Valid labels are: {CRIME_TYPES}")
            # Remove invalid labels
            df = df[df[label_column].isin(CRIME_TYPES)]
            logger.info(f"After removing invalid labels: {len(df)} samples")
        
        # Convert to list of dictionaries
        data = []
        for _, row in df.iterrows():
            data.append({
                "text": str(row[text_column]).strip(),
                "label": str(row[label_column]).strip()
            })
        
        # Convert labels to ids
        for item in data:
            item['label'] = label2id[item['label']]
        
        # Show class distribution
        label_counts = df[label_column].value_counts()
        logger.info("Class distribution:")
        for label, count in label_counts.items():
            logger.info(f"  {label}: {count} samples")
        
        # Split into train and validation sets
        train_data, val_data = train_test_split(
            data, 
            test_size=0.2, 
            random_state=42,
            stratify=[item['label'] for item in data]
        )
        
        logger.info(f"Dataset split: {len(train_data)} training, {len(val_data)} validation samples")
        
        # Create HuggingFace datasets
        train_dataset = Dataset.from_list(train_data)
        val_dataset = Dataset.from_list(val_data)
        
        return train_dataset, val_dataset
    
    def load_json_data(self, json_path: str) -> Dataset:
        """Load data from JSON format (backward compatibility)"""
        logger.info(f"Loading dataset from {json_path}")
        
        with open(json_path, 'r', encoding='utf-8') as f:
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
        weight_decay: float = 0.01,
        save_steps: int = 500,
        eval_steps: int = 500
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
            evaluation_strategy="steps",
            eval_steps=eval_steps,
            save_strategy="steps",
            save_steps=save_steps,
            load_best_model_at_end=True,
            metric_for_best_model="weighted_f1",
            greater_is_better=True,
            save_total_limit=3,
            dataloader_num_workers=4,
            remove_unused_columns=False,
            report_to=None,  # Disable wandb/tensorboard logging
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
        
        # Save label mappings
        with open(os.path.join(self.output_dir, "label_mappings.json"), "w") as f:
            json.dump({
                "label2id": label2id,
                "id2label": id2label,
                "crime_types": CRIME_TYPES
            }, f, indent=2)
        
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

def create_sample_csv():
    """Create a sample CSV file with the expected format"""
    sample_data = [
        {"text": "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.", "label": "theft"},
        {"text": "Two individuals were involved in a physical altercation at the local bar, resulting in injuries.", "label": "assault"},
        {"text": "The victim received fraudulent emails claiming to be from their bank.", "label": "cybercrime"},
        {"text": "A person was cheated by a fake online seller who took payment but never delivered goods.", "label": "fraud"},
        {"text": "Police found illegal drugs in a vehicle during a routine traffic check.", "label": "drug_offense"},
        {"text": "A vehicle was caught running a red light at the main intersection.", "label": "traffic_violation"},
        {"text": "A woman reported domestic violence by her husband, including physical abuse.", "label": "domestic_violence"},
        {"text": "Vandals broke the windows and damaged the exterior of a local shop.", "label": "property_damage"},
        {"text": "A person reported receiving threatening phone calls from an unknown number.", "label": "harassment"},
        {"text": "A person reported finding a suspicious package left outside their house.", "label": "other"},
    ]
    
    df = pd.DataFrame(sample_data)
    df.to_csv("sample_fir_dataset.csv", index=False)
    logger.info("Sample CSV file created: sample_fir_dataset.csv")

def main():
    """Main training function"""
    parser = argparse.ArgumentParser(description="Fine-tune FIR classification model")
    parser.add_argument("--data_path", type=str, required=False, 
                       help="Path to CSV or JSON file containing FIR data")
    parser.add_argument("--text_column", type=str, default="text",
                       help="Name of the text column in CSV (default: text)")
    parser.add_argument("--label_column", type=str, default="label",
                       help="Name of the label column in CSV (default: label)")
    parser.add_argument("--model_name", type=str, default="bert-base-multilingual-cased",
                       help="Base model to fine-tune (default: bert-base-multilingual-cased)")
    parser.add_argument("--output_dir", type=str, default="./fir_classifier_model",
                       help="Directory to save the fine-tuned model (default: ./fir_classifier_model)")
    parser.add_argument("--num_epochs", type=int, default=3,
                       help="Number of training epochs (default: 3)")
    parser.add_argument("--batch_size", type=int, default=8,
                       help="Training batch size (default: 8)")
    parser.add_argument("--learning_rate", type=float, default=2e-5,
                       help="Learning rate (default: 2e-5)")
    parser.add_argument("--max_length", type=int, default=512,
                       help="Maximum sequence length (default: 512)")
    parser.add_argument("--create_sample", action="store_true",
                       help="Create a sample CSV file and exit")
    
    args = parser.parse_args()
    
    if args.create_sample:
        create_sample_csv()
        return
    
    if not args.data_path:
        parser.error("--data_path is required when not creating sample")
    
    # Configuration
    config = {
        "data_path": args.data_path,
        "text_column": args.text_column,
        "label_column": args.label_column,
        "model_name": args.model_name,
        "output_dir": args.output_dir,
        "num_epochs": args.num_epochs,
        "batch_size": args.batch_size,
        "learning_rate": args.learning_rate,
        "max_length": args.max_length
    }
    
    # Initialize trainer
    trainer = FIRClassifierTrainer(
        model_name=config["model_name"],
        output_dir=config["output_dir"],
        max_length=config["max_length"]
    )
    
    try:
        # Load data based on file extension
        if config["data_path"].endswith('.csv'):
            train_dataset, val_dataset = trainer.load_csv_data(
                config["data_path"], 
                config["text_column"], 
                config["label_column"]
            )
        elif config["data_path"].endswith('.json'):
            train_dataset, val_dataset = trainer.load_json_data(config["data_path"])
        else:
            raise ValueError("Data file must be CSV or JSON format")
        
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
        
        # Instructions for using the fine-tuned model
        print("\n📋 NEXT STEPS:")
        print("1. Update main.py to use your fine-tuned model:")
        print(f"   model_name = '{config['output_dir']}'")
        print("2. Restart the API server")
        print("3. Test with your FIR data")
        
    except Exception as e:
        logger.error(f"Training failed: {str(e)}")
        raise

if __name__ == "__main__":
    main() 