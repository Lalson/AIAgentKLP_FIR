# 🎯 FIR Classification Model Fine-tuning Guide

This guide will help you fine-tune the FIR classification model with your own labeled data in CSV format.

## 📋 Prerequisites

1. **Python Environment**: Make sure you have the virtual environment activated
2. **Dependencies**: All required packages are installed via `requirements.txt`
3. **Data**: Your labeled FIR dataset in CSV format

## 📊 CSV Data Format

Your CSV file should have the following structure:

```csv
text,label
"A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.",theft
"Two individuals were involved in a physical altercation at the local bar, resulting in injuries.",assault
"The victim received fraudulent emails claiming to be from their bank.",cybercrime
```

### Required Columns:
- **`text`**: The FIR description (can be in Malayalam, English, or mixed)
- **`label`**: The crime type (must be one of the predefined types)

### Valid Crime Types:
- `theft`
- `assault`
- `cybercrime`
- `fraud`
- `drug_offense`
- `traffic_violation`
- `domestic_violence`
- `property_damage`
- `harassment`
- `other`

## 🚀 Step-by-Step Fine-tuning Process

### 1. Prepare Your Data

Create a CSV file with your labeled FIR data. You can use the sample as a reference:

```bash
# Create a sample CSV to understand the format
python fine_tune_csv.py --create_sample
```

### 2. Run Fine-tuning

```bash
# Basic fine-tuning with default parameters
python fine_tune_csv.py --data_path your_fir_data.csv

# Advanced fine-tuning with custom parameters
python fine_tune_csv.py \
    --data_path your_fir_data.csv \
    --text_column "fir_description" \
    --label_column "crime_type" \
    --num_epochs 5 \
    --batch_size 16 \
    --learning_rate 3e-5 \
    --output_dir "./my_fine_tuned_model"
```

### 3. Available Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `--data_path` | Required | Path to your CSV file |
| `--text_column` | `text` | Name of the text column in CSV |
| `--label_column` | `label` | Name of the label column in CSV |
| `--model_name` | `bert-base-multilingual-cased` | Base model to fine-tune |
| `--output_dir` | `./fir_classifier_model` | Directory to save the model |
| `--num_epochs` | `3` | Number of training epochs |
| `--batch_size` | `8` | Training batch size |
| `--learning_rate` | `2e-5` | Learning rate |
| `--max_length` | `512` | Maximum sequence length |

### 4. Update the API to Use Fine-tuned Model

After training, update `main.py` to use your fine-tuned model:

```python
# Change this line in main.py
model_name = "./my_fine_tuned_model"  # Path to your fine-tuned model
```

### 5. Restart the API Server

```bash
# Stop the current server (Ctrl+C)
# Then restart with the updated model
uvicorn main:app --reload
```

## 📈 Training Best Practices

### Data Quality
1. **Balanced Classes**: Ensure each crime type has sufficient examples (at least 50-100 per class)
2. **Quality Labels**: Have legal experts review and validate the labels
3. **Diverse Data**: Include FIRs from different police stations and regions
4. **Language Mix**: Include both Malayalam and English FIRs

### Training Parameters
1. **Learning Rate**: Start with `2e-5` and adjust based on performance
2. **Batch Size**: Use larger batch sizes (16-32) if you have enough GPU memory
3. **Epochs**: Start with 3-5 epochs and monitor for overfitting
4. **Validation**: The script automatically splits data 80/20 for training/validation

### Monitoring Training
The script will show:
- Training progress and loss
- Validation metrics (accuracy, F1-score)
- Per-class performance
- Final evaluation results

## 🔍 Example Training Session

```bash
$ python fine_tune_csv.py --data_path kerala_fir_data.csv --num_epochs 5

INFO:__main__:Loading dataset from kerala_fir_data.csv
INFO:__main__:CSV loaded successfully. Shape: (1000, 2)
INFO:__main__:Class distribution:
  theft: 150 samples
  assault: 120 samples
  cybercrime: 100 samples
  ...
INFO:__main__:Dataset split: 800 training, 200 validation samples
INFO:__main__:Loading model: bert-base-multilingual-cased
INFO:__main__:Training started...
...
INFO:__main__:Training completed. Results: {'train_loss': 0.234, ...}

==================================================
TRAINING COMPLETED
==================================================
Final Accuracy: 0.8945
Final Weighted F1: 0.8923
Final Macro F1: 0.8856
==================================================

📋 NEXT STEPS:
1. Update main.py to use your fine-tuned model:
   model_name = './fir_classifier_model'
2. Restart the API server
3. Test with your FIR data
```

## 🧪 Testing Your Fine-tuned Model

After updating the model path and restarting the server:

```bash
# Test with a drinking and driving case
curl -X POST "http://localhost:8000/classify_fir" \
     -H "Content-Type: application/json" \
     -d '{
       "text": "Driver was arrested for driving under the influence of alcohol, blood alcohol level was 0.15."
     }' | python3 -m json.tool
```

Expected output (after fine-tuning):
```json
{
  "crime_type": "traffic_violation",
  "confidence": 0.92,
  "model_used": "./fir_classifier_model"
}
```

## 📊 Data Collection Tips

### For Better Results:
1. **Minimum Data**: At least 500-1000 labeled FIRs
2. **Class Balance**: Try to have similar numbers of examples per crime type
3. **Real Data**: Use actual FIR descriptions from Kerala Police
4. **Language Coverage**: Include both Malayalam and English
5. **Geographic Diversity**: Collect from different districts

### Data Sources:
- Kerala Police FIR database
- Police station records
- Legal case files
- Anonymized police reports

## 🚨 Troubleshooting

### Common Issues:

1. **"Invalid labels found"**
   - Check that your labels match the exact crime type names
   - Use the `--create_sample` flag to see valid labels

2. **"Text column not found"**
   - Check your CSV column names
   - Use `--text_column` and `--label_column` to specify correct names

3. **Low accuracy after training**
   - Increase training data
   - Check for class imbalance
   - Try different learning rates
   - Increase number of epochs

4. **Out of memory errors**
   - Reduce batch size
   - Reduce max_length
   - Use gradient accumulation

### Performance Optimization:

```bash
# For faster training with GPU
export CUDA_VISIBLE_DEVICES=0

# For CPU-only training (slower but works)
export CUDA_VISIBLE_DEVICES=""
```

## 📁 Output Files

After training, you'll get:
- `fir_classifier_model/` - The fine-tuned model
- `fir_classifier_model/config.json` - Model configuration
- `fir_classifier_model/pytorch_model.bin` - Model weights
- `fir_classifier_model/tokenizer.json` - Tokenizer
- `fir_classifier_model/label_mappings.json` - Label mappings
- `fir_classifier_model/logs/` - Training logs

## 🎯 Expected Results

With good quality data (1000+ samples), you should achieve:
- **Accuracy**: 85-95%
- **F1-Score**: 80-90%
- **Confidence**: 0.7-0.95 for correct predictions

The model will be much more accurate than the untrained version and should correctly classify drinking and driving cases as `traffic_violation` instead of random predictions.

## 🔄 Continuous Improvement

1. **Collect More Data**: More labeled FIRs improve accuracy
2. **Retrain Periodically**: Retrain with new data every few months
3. **Monitor Performance**: Track accuracy on new FIRs
4. **Feedback Loop**: Use police feedback to improve labeling

---

**🎉 You're now ready to fine-tune your FIR classification model!** 