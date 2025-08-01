"""
Simplified Fine-tuning script for Kerala Police FIR Classification Model
This script demonstrates the complete fine-tuning process with CSV data.
"""

import json
import os
import logging
import pandas as pd
import numpy as np
from typing import Dict, List, Any
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    TrainingArguments,
    Trainer
)
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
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

def load_csv_data(csv_path: str, text_column: str = "text", label_column: str = "label"):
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
    
    # Show class distribution
    label_counts = df[label_column].value_counts()
    logger.info("Class distribution:")
    for label, count in label_counts.items():
        logger.info(f"  {label}: {count} samples")
    
    return df

def prepare_datasets(df, text_column="text", label_column="label"):
    """Prepare training and validation datasets"""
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
    
    # Split into train and validation sets
    train_data, val_data = train_test_split(
        data, 
        test_size=0.2, 
        random_state=42
    )
    
    logger.info(f"Dataset split: {len(train_data)} training, {len(val_data)} validation samples")
    
    return train_data, val_data

def tokenize_function(examples, tokenizer, max_length=512):
    """Tokenize the input texts"""
    return tokenizer(
        examples["text"],
        padding="max_length",
        truncation=True,
        max_length=max_length,
        return_tensors="pt"
    )

def compute_metrics(eval_pred):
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

def main():
    """Main training function"""
    parser = argparse.ArgumentParser(description="Fine-tune FIR classification model")
    parser.add_argument("--data_path", type=str, required=True, 
                       help="Path to CSV file containing FIR data")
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
    
    args = parser.parse_args()
    
    try:
        # Load data
        df = load_csv_data(args.data_path, args.text_column, args.label_column)
        train_data, val_data = prepare_datasets(df, args.text_column, args.label_column)
        
        # Load tokenizer and model
        logger.info(f"Loading tokenizer: {args.model_name}")
        tokenizer = AutoTokenizer.from_pretrained(args.model_name)
        
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        
        logger.info(f"Loading model: {args.model_name}")
        model = AutoModelForSequenceClassification.from_pretrained(
            args.model_name,
            num_labels=len(CRIME_TYPES),
            id2label=id2label,
            label2id=label2id,
            problem_type="single_label_classification"
        )
        
        # Tokenize datasets
        logger.info("Tokenizing datasets...")
        
        def tokenize_train(examples):
            return tokenize_function(examples, tokenizer, args.max_length)
        
        def tokenize_val(examples):
            return tokenize_function(examples, tokenizer, args.max_length)
        
        # Convert to simple format for training
        train_texts = [item["text"] for item in train_data]
        train_labels = [item["label"] for item in train_data]
        val_texts = [item["text"] for item in val_data]
        val_labels = [item["label"] for item in val_data]
        
        # Tokenize
        train_encodings = tokenizer(
            train_texts, 
            truncation=True, 
            padding=True, 
            max_length=args.max_length,
            return_tensors="pt"
        )
        val_encodings = tokenizer(
            val_texts, 
            truncation=True, 
            padding=True, 
            max_length=args.max_length,
            return_tensors="pt"
        )
        
        # Create simple dataset class
        class SimpleDataset(torch.utils.data.Dataset):
            def __init__(self, encodings, labels):
                self.encodings = encodings
                self.labels = labels

            def __getitem__(self, idx):
                item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
                item['labels'] = torch.tensor(self.labels[idx])
                return item

            def __len__(self):
                return len(self.labels)
        
        train_dataset = SimpleDataset(train_encodings, train_labels)
        val_dataset = SimpleDataset(val_encodings, val_labels)
        
        # Setup training arguments
        training_args = TrainingArguments(
            output_dir=args.output_dir,
            num_train_epochs=args.num_epochs,
            per_device_train_batch_size=args.batch_size,
            per_device_eval_batch_size=args.batch_size,
            learning_rate=args.learning_rate,
            warmup_steps=100,
            weight_decay=0.01,
            logging_dir=f"{args.output_dir}/logs",
            logging_steps=10,
            evaluation_strategy="epoch",
            save_strategy="epoch",
            load_best_model_at_end=True,
            metric_for_best_model="weighted_f1",
            greater_is_better=True,
            save_total_limit=3,
            remove_unused_columns=False,
            report_to=None,  # Disable wandb/tensorboard logging
        )
        
        # Initialize trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=val_dataset,
            tokenizer=tokenizer,
            compute_metrics=compute_metrics,
        )
        
        # Start training
        logger.info("Starting model training...")
        train_result = trainer.train()
        
        # Save the model
        trainer.save_model()
        tokenizer.save_pretrained(args.output_dir)
        
        # Save label mappings
        with open(os.path.join(args.output_dir, "label_mappings.json"), "w") as f:
            json.dump({
                "label2id": label2id,
                "id2label": id2label,
                "crime_types": CRIME_TYPES
            }, f, indent=2)
        
        # Evaluate the model
        evaluation_results = trainer.evaluate()
        
        logger.info("Training completed successfully!")
        logger.info(f"Model saved to: {args.output_dir}")
        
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
        print(f"   model_name = '{args.output_dir}'")
        print("2. Restart the API server")
        print("3. Test with your FIR data")
        
    except Exception as e:
        logger.error(f"Training failed: {str(e)}")
        raise

if __name__ == "__main__":
    main() 