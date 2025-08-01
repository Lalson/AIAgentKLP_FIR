# Kerala Police FIR Classification API

A FastAPI-based backend system that uses NLP to automatically classify FIRs (First Information Reports) based on crime type using multilingual transformer models.

## Features

- **Multilingual Support**: Uses `bert-base-multilingual-cased` for handling Malayalam, English, and other languages
- **RESTful API**: Clean FastAPI endpoints with automatic documentation
- **Type Safety**: Full Pydantic validation and typing
- **Error Handling**: Comprehensive error handling and logging
- **Health Monitoring**: Built-in health check endpoints

## Crime Types Supported

The system can classify FIRs into the following crime categories:
- Theft
- Assault
- Cybercrime
- Fraud
- Drug Offense
- Traffic Violation
- Domestic Violence
- Property Damage
- Harassment
- Other

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

### 3. Test the API

```bash
curl -X POST "http://localhost:8000/classify_fir" \
     -H "Content-Type: application/json" \
     -d '{
       "text": "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus."
     }'
```

Expected response:
```json
{
  "crime_type": "theft",
  "confidence": 0.85,
  "model_used": "bert-base-multilingual-cased"
}
```

## API Endpoints

### POST /classify_fir
Classify FIR text and predict crime type.

**Request Body:**
```json
{
  "text": "FIR description text (10-2000 characters)"
}
```

**Response:**
```json
{
  "crime_type": "predicted_crime_type",
  "confidence": 0.85,
  "model_used": "bert-base-multilingual-cased"
}
```

### GET /health
Health check endpoint to verify system status.

### GET /
Root endpoint with API information.

## Model Fine-tuning Guide

To improve classification accuracy with your specific FIR dataset, follow these steps:

### 1. Data Preparation

Create a labeled dataset with the following structure:
```json
[
  {
    "text": "FIR description in Malayalam/English",
    "label": "theft"
  },
  {
    "text": "Another FIR description",
    "label": "assault"
  }
]
```

### 2. Fine-tuning Script

Create a `fine_tune.py` script:

```python
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    TrainingArguments, 
    Trainer
)
from datasets import Dataset
import json

# Load your dataset
with open('fir_dataset.json', 'r') as f:
    data = json.load(f)

# Convert to HuggingFace Dataset format
dataset = Dataset.from_list(data)

# Load tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")
model = AutoModelForSequenceClassification.from_pretrained(
    "bert-base-multilingual-cased",
    num_labels=len(CRIME_TYPES)
)

# Tokenize dataset
def tokenize_function(examples):
    return tokenizer(
        examples["text"], 
        padding="max_length", 
        truncation=True,
        max_length=512
    )

tokenized_dataset = dataset.map(tokenize_function, batched=True)

# Training arguments
training_args = TrainingArguments(
    output_dir="./fir_classifier_model",
    num_train_epochs=3,
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    warmup_steps=500,
    weight_decay=0.01,
    logging_dir="./logs",
    logging_steps=10,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
)

# Initialize trainer
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    eval_dataset=tokenized_dataset,  # Use separate validation set in practice
)

# Start training
trainer.train()

# Save the fine-tuned model
trainer.save_model("./fir_classifier_model")
tokenizer.save_pretrained("./fir_classifier_model")
```

### 3. Update the API

After fine-tuning, update the `model_name` in `main.py`:

```python
# Change from
model_name = "bert-base-multilingual-cased"

# To
model_name = "./fir_classifier_model"
```

### 4. Data Collection Tips

For better fine-tuning results:

1. **Diverse Data**: Collect FIRs from different police stations across Kerala
2. **Language Mix**: Include both Malayalam and English FIRs
3. **Balanced Classes**: Ensure each crime type has sufficient examples
4. **Quality Labels**: Have legal experts review and validate the labels
5. **Data Augmentation**: Use techniques like back-translation for limited data

### 5. Evaluation Metrics

Monitor these metrics during fine-tuning:
- Accuracy
- F1-Score (especially for imbalanced classes)
- Precision and Recall per crime type
- Confusion Matrix

## Production Deployment

### Environment Variables
```bash
export MODEL_PATH="./fir_classifier_model"
export LOG_LEVEL="INFO"
export MAX_TEXT_LENGTH=2000
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Security Considerations

1. **Input Validation**: All inputs are validated using Pydantic
2. **Rate Limiting**: Consider adding rate limiting for production
3. **Authentication**: Add API key or JWT authentication
4. **HTTPS**: Use HTTPS in production
5. **Model Security**: Ensure model files are not exposed publicly

## Performance Optimization

1. **GPU Acceleration**: The system automatically uses GPU if available
2. **Model Caching**: Model is loaded once at startup
3. **Batch Processing**: For high-volume scenarios, implement batch endpoints
4. **Model Quantization**: Consider quantizing the model for faster inference

## Troubleshooting

### Common Issues

1. **CUDA Out of Memory**: Reduce batch size or use CPU
2. **Model Loading Failures**: Check internet connection for model download
3. **Text Length Errors**: Ensure input text is between 10-2000 characters

### Logs
Check application logs for detailed error information:
```bash
tail -f logs/app.log
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions, please contact the development team or create an issue in the repository. 