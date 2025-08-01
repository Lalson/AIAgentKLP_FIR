#!/bin/bash

# 🚀 Kerala Police FIR Classification & NER API Deployment Script

echo "🚀 Deploying Kerala Police FIR Classification & NER API..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Build the Docker image
echo "📦 Building Docker image..."
docker build -t kerala-police-fir-api .

if [ $? -ne 0 ]; then
    echo "❌ Docker build failed!"
    exit 1
fi

# Stop existing container if running
echo "🛑 Stopping existing container..."
docker stop kerala-police-fir-api 2>/dev/null || true
docker rm kerala-police-fir-api 2>/dev/null || true

# Run the container
echo "🚀 Starting the API server..."
docker run -d \
    --name kerala-police-fir-api \
    -p 8000:8000 \
    --restart unless-stopped \
    -e MODEL_CACHE_DIR=/app/models \
    -e LOG_LEVEL=INFO \
    kerala-police-fir-api

if [ $? -ne 0 ]; then
    echo "❌ Failed to start container!"
    exit 1
fi

# Wait for the server to start
echo "⏳ Waiting for server to start..."
sleep 30

# Test the health endpoint
echo "🏥 Testing health endpoint..."
response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health)

if [ "$response" = "200" ]; then
    echo "✅ API is running successfully!"
    echo ""
    echo "📊 API Information:"
    echo "   URL: http://localhost:8000"
    echo "   Health Check: http://localhost:8000/health"
    echo "   Documentation: http://localhost:8000/docs"
    echo ""
    echo "🧪 Test the API with:"
    echo "   curl -X POST http://localhost:8000/classify_fir \\"
    echo "        -H \"Content-Type: application/json\" \\"
    echo "        -d '{\"text\": \"ഒരു ഇരുചക്രവാഹനത്തിൽ സഞ്ചരിച്ച രണ്ട് അജ്ഞാതൻ എറണാകുളം എംജി റോഡിൽ എന്റെ ബാഗ് കവർച്ച ചെയ്തു.\"}'"
    echo ""
    echo "🎉 Deployment completed successfully!"
else
    echo "❌ Health check failed! Status code: $response"
    echo "📋 Container logs:"
    docker logs kerala-police-fir-api
    exit 1
fi 