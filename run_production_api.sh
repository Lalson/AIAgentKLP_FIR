#!/bin/bash

# Production API Runner
export ENVIRONMENT=production
export LOG_LEVEL=INFO
export WORKERS=4

echo "🚀 Starting Kerala Police FIR API in Production Mode"
echo "Environment: $ENVIRONMENT"
echo "Workers: $WORKERS"
echo ""

# Create logs directory
mkdir -p logs

# Start the API with production settings
python3 -m uvicorn main:app \
    --host 0.0.0.0 \
    --port 8000 \
    --workers $WORKERS \
    --log-level info \
    --access-log \
    --reload false
