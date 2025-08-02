#!/usr/bin/env python3
"""
Quick fine-tuning script for FIR classification model
"""

import pandas as pd
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import AutoTokenizer, AutoModelForSequenceClassification, AdamW
from sklearn.model_selection import train_test_split
import logging
import os
from tqdm import tqdm

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crime types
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
    "snatching",
    "other"
]

# Create label mappings
label2id = {label: idx for idx, label in enumerate(CRIME_TYPES)}
id2label = {idx: label for label, idx in label2id.items()}

class FIRDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_length=512):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]

        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )

        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def load_and_prepare_data(csv_path):
    """Load and prepare the dataset"""
    logger.info(f"Loading dataset from {csv_path}")
    
    # Load CSV
    df = pd.read_csv(csv_path)
    logger.info(f"CSV loaded successfully. Shape: {df.shape}")
    logger.info(f"Columns: {list(df.columns)}")
    
    # Clean data
    df = df.dropna(subset=['text', 'label'])
    df = df[df['label'].isin(CRIME_TYPES)]
    logger.info(f"After cleaning: {len(df)} samples")
    
    # Show class distribution
    logger.info("Class distribution:")
    for crime_type in CRIME_TYPES:
        count = len(df[df['label'] == crime_type])
        logger.info(f"  {crime_type}: {count} samples")
    
    # Convert labels to IDs
    df['label_id'] = df['label'].map(label2id)
    
    # Split data
    train_texts, val_texts, train_labels, val_labels = train_test_split(
        df['text'].tolist(),
        df['label_id'].tolist(),
        test_size=0.2,
        random_state=42,
        stratify=df['label_id']
    )
    
    logger.info(f"Dataset split: {len(train_texts)} training, {len(val_texts)} validation samples")
    
    return train_texts, val_texts, train_labels, val_labels

def train_model(train_texts, val_texts, train_labels, val_labels, output_dir):
    """Train the model"""
    logger.info("Loading tokenizer and model...")
    
    # Load tokenizer
    tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
    
    # Load model
    model = AutoModelForSequenceClassification.from_pretrained(
        "bert-base-multilingual-cased",
        num_labels=len(CRIME_TYPES),
        id2label=id2label,
        label2id=label2id
    )
    
    # Create datasets
    train_dataset = FIRDataset(train_texts, train_labels, tokenizer)
    val_dataset = FIRDataset(val_texts, val_labels, tokenizer)
    
    # Create dataloaders
    train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=8, shuffle=False)
    
    # Setup training
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model.to(device)
    
    optimizer = AdamW(model.parameters(), lr=2e-5)
    criterion = torch.nn.CrossEntropyLoss()
    
    # Training loop
    num_epochs = 5
    logger.info(f"Starting training for {num_epochs} epochs...")
    
    for epoch in range(num_epochs):
        model.train()
        total_loss = 0
        
        progress_bar = tqdm(train_loader, desc=f"Epoch {epoch+1}/{num_epochs}")
        
        for batch in progress_bar:
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels = batch['labels'].to(device)
            
            optimizer.zero_grad()
            
            outputs = model(input_ids=input_ids, attention_mask=attention_mask)
            loss = criterion(outputs.logits, labels)
            
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            progress_bar.set_postfix({'loss': f'{loss.item():.4f}'})
        
        # Validation
        model.eval()
        val_loss = 0
        correct = 0
        total = 0
        
        with torch.no_grad():
            for batch in val_loader:
                input_ids = batch['input_ids'].to(device)
                attention_mask = batch['attention_mask'].to(device)
                labels = batch['labels'].to(device)
                
                outputs = model(input_ids=input_ids, attention_mask=attention_mask)
                loss = criterion(outputs.logits, labels)
                val_loss += loss.item()
                
                _, predicted = torch.max(outputs.logits, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
        
        avg_train_loss = total_loss / len(train_loader)
        avg_val_loss = val_loss / len(val_loader)
        accuracy = correct / total
        
        logger.info(f"Epoch {epoch+1}: Train Loss: {avg_train_loss:.4f}, Val Loss: {avg_val_loss:.4f}, Accuracy: {accuracy:.4f}")
    
    # Save the model
    logger.info(f"Saving model to {output_dir}")
    os.makedirs(output_dir, exist_ok=True)
    
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    
    # Save label mappings
    import json
    with open(os.path.join(output_dir, 'label_mappings.json'), 'w') as f:
        json.dump({
            'label2id': label2id,
            'id2label': id2label,
            'crime_types': CRIME_TYPES
        }, f, indent=2)
    
    logger.info("Training completed successfully!")
    return model, tokenizer

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Quick fine-tuning for FIR classification")
    parser.add_argument("--data_path", type=str, required=True, help="Path to CSV file")
    parser.add_argument("--output_dir", type=str, default="./fir_classifier_fine_tuned", help="Output directory")
    parser.add_argument("--num_epochs", type=int, default=5, help="Number of training epochs")
    
    args = parser.parse_args()
    
    # Load and prepare data
    train_texts, val_texts, train_labels, val_labels = load_and_prepare_data(args.data_path)
    
    # Train model
    model, tokenizer = train_model(train_texts, val_texts, train_labels, val_labels, args.output_dir)
    
    logger.info(f"Fine-tuned model saved to: {args.output_dir}")
    logger.info("You can now update main.py to use this model by changing:")
    logger.info(f"model_name = '{args.output_dir}'")

if __name__ == "__main__":
    main() 