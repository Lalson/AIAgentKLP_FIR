#!/bin/bash

# 🌍 Global Deployment Setup for Kerala Police FIR System
# This script sets up global deployment using Firebase Hosting + Google Cloud Run

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🌍 Setting up Global Deployment${NC}"
echo ""

# Function to print status
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Step 1: Check prerequisites
echo -e "${BLUE}📋 Step 1: Checking Prerequisites${NC}"

# Check if Firebase CLI is installed
if ! command -v firebase &> /dev/null; then
    print_warning "Firebase CLI not found. Installing..."
    npm install -g firebase-tools
    print_status "Firebase CLI installed"
else
    print_status "Firebase CLI is installed"
fi

# Check if Google Cloud CLI is installed
if ! command -v gcloud &> /dev/null; then
    print_warning "Google Cloud CLI not found. Please install it:"
    echo "  Visit: https://cloud.google.com/sdk/docs/install"
    echo "  Or run: curl https://sdk.cloud.google.com | bash"
    echo ""
    read -p "Press Enter after installing Google Cloud CLI, or Ctrl+C to cancel..."
else
    print_status "Google Cloud CLI is installed"
fi

echo ""

# Step 2: Setup Firebase Project
echo -e "${BLUE}🔥 Step 2: Setting up Firebase Project${NC}"

# Check if user is logged in to Firebase
if ! firebase projects:list &> /dev/null; then
    print_warning "Please login to Firebase first..."
    firebase login
fi

# Initialize Firebase project
if [ ! -f "kerala-police-fir-webapp/.firebaserc" ]; then
    cd kerala-police-fir-webapp
    print_status "Initializing Firebase project..."
    firebase init hosting
    cd ..
else
    print_status "Firebase project already initialized"
fi

echo ""

# Step 3: Setup Google Cloud Project
echo -e "${BLUE}☁️  Step 3: Setting up Google Cloud Project${NC}"

# Check if user is logged in to Google Cloud
if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | grep -q .; then
    print_warning "Please login to Google Cloud first..."
    gcloud auth login
fi

# List available projects
print_status "Available Google Cloud projects:"
gcloud projects list --format="table(projectId,name)"

echo ""
read -p "Enter your Google Cloud Project ID (or press Enter to create new): " PROJECT_ID

if [ -z "$PROJECT_ID" ]; then
    PROJECT_ID="kerala-police-fir-$(date +%s)"
    print_status "Creating new project: $PROJECT_ID"
    gcloud projects create $PROJECT_ID --name="Kerala Police FIR System"
fi

# Set the project
gcloud config set project $PROJECT_ID

# Enable required APIs
print_status "Enabling required APIs..."
gcloud services enable cloudbuild.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable containerregistry.googleapis.com

echo ""

# Step 4: Create Dockerfile for Cloud Run
echo -e "${BLUE}🐳 Step 4: Creating Cloud Run Configuration${NC}"

cat > Dockerfile.cloudrun << 'EOF'
# Cloud Run optimized Dockerfile
FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create logs directory
RUN mkdir -p logs

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8080/health || exit 1

# Run the application
CMD exec uvicorn main:app --host 0.0.0.0 --port $PORT --workers 1
EOF

print_status "Cloud Run Dockerfile created"

# Step 5: Create deployment scripts
echo -e "${BLUE}📝 Step 5: Creating Deployment Scripts${NC}"

# Frontend deployment script
cat > deploy_frontend.sh << 'EOF'
#!/bin/bash

echo "🚀 Deploying Frontend to Firebase Hosting..."

cd kerala-police-fir-webapp

# Build the frontend
echo "Building frontend..."
npm run build

# Deploy to Firebase
echo "Deploying to Firebase Hosting..."
firebase deploy --only hosting

echo "✅ Frontend deployed successfully!"
echo "🌐 Your frontend is now live at: https://your-project-id.web.app"
EOF

chmod +x deploy_frontend.sh

# Backend deployment script
cat > deploy_backend.sh << 'EOF'
#!/bin/bash

PROJECT_ID=${1:-$(gcloud config get-value project)}
REGION=${2:-us-central1}

echo "🚀 Deploying Backend to Google Cloud Run..."
echo "Project: $PROJECT_ID"
echo "Region: $REGION"

# Build and push Docker image
echo "Building Docker image..."
gcloud builds submit --tag gcr.io/$PROJECT_ID/kerala-police-fir-api

# Deploy to Cloud Run
echo "Deploying to Cloud Run..."
gcloud run deploy kerala-police-fir-api \
    --image gcr.io/$PROJECT_ID/kerala-police-fir-api \
    --platform managed \
    --region $REGION \
    --allow-unauthenticated \
    --memory 2Gi \
    --cpu 2 \
    --max-instances 10 \
    --set-env-vars ENVIRONMENT=production,LOG_LEVEL=INFO

# Get the service URL
SERVICE_URL=$(gcloud run services describe kerala-police-fir-api --region=$REGION --format="value(status.url)")

echo "✅ Backend deployed successfully!"
echo "🔧 API URL: $SERVICE_URL"
echo "📚 API Docs: $SERVICE_URL/docs"
echo "🏥 Health Check: $SERVICE_URL/health"
EOF

chmod +x deploy_backend.sh

# Full deployment script
cat > deploy_global.sh << 'EOF'
#!/bin/bash

echo "🌍 Starting Global Deployment..."

# Deploy backend first
echo "🔧 Deploying Backend..."
./deploy_backend.sh

# Get the backend URL
PROJECT_ID=$(gcloud config get-value project)
REGION=${1:-us-central1}
BACKEND_URL=$(gcloud run services describe kerala-police-fir-api --region=$REGION --format="value(status.url)")

# Update frontend API URL
echo "Updating frontend API configuration..."
cd kerala-police-fir-webapp/src/services

# Create production API configuration
cat > api.prod.ts << APIEOF
const API_BASE_URL = '$BACKEND_URL';

export const apiConfig = {
  baseURL: API_BASE_URL,
  endpoints: {
    classify: '/classify_fir',
    health: '/health',
    docs: '/docs'
  }
};

export const makeApiRequest = async (endpoint: string, data?: any) => {
  const response = await fetch(\`\${apiConfig.baseURL}\${endpoint}\`, {
    method: data ? 'POST' : 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
    body: data ? JSON.stringify(data) : undefined,
  });
  
  if (!response.ok) {
    throw new Error(\`API request failed: \${response.statusText}\`);
  }
  
  return response.json();
};
APIEOF

cd ../../..

# Deploy frontend
echo "🌐 Deploying Frontend..."
./deploy_frontend.sh

echo ""
echo "🎉 Global Deployment Complete!"
echo ""
echo "📊 Deployment Summary:"
echo "  🔧 Backend API: $BACKEND_URL"
echo "  🌐 Frontend: https://your-project-id.web.app"
echo "  📚 API Docs: $BACKEND_URL/docs"
echo "  🏥 Health Check: $BACKEND_URL/health"
echo ""
echo "🌍 Your system is now globally accessible!"
EOF

chmod +x deploy_global.sh

print_status "Deployment scripts created"

echo ""

# Step 6: Create configuration files
echo -e "${BLUE}⚙️  Step 6: Creating Configuration Files${NC}"

# Update frontend API configuration
cat > kerala-police-fir-webapp/src/services/api.prod.ts << 'EOF'
// Production API configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'https://your-backend-url.run.app';

export const apiConfig = {
  baseURL: API_BASE_URL,
  endpoints: {
    classify: '/classify_fir',
    health: '/health',
    docs: '/docs'
  }
};

export const makeApiRequest = async (endpoint: string, data?: any) => {
  const response = await fetch(`${apiConfig.baseURL}${endpoint}`, {
    method: data ? 'POST' : 'GET',
    headers: {
      'Content-Type': 'application/json',
    },
    body: data ? JSON.stringify(data) : undefined,
  });
  
  if (!response.ok) {
    throw new Error(`API request failed: ${response.statusText}`);
  }
  
  return response.json();
};
EOF

print_status "Production API configuration created"

echo ""

# Step 7: Final instructions
echo -e "${BLUE}📋 Step 7: Deployment Instructions${NC}"
echo ""

print_status "Global deployment setup completed!"
echo ""

echo "🚀 To deploy globally, run these commands:"
echo ""
echo "1. Deploy Backend (Google Cloud Run):"
echo "   ./deploy_backend.sh"
echo ""
echo "2. Deploy Frontend (Firebase Hosting):"
echo "   ./deploy_frontend.sh"
echo ""
echo "3. Or deploy both at once:"
echo "   ./deploy_global.sh"
echo ""

echo "📊 After deployment, your system will be accessible at:"
echo "  🌐 Frontend: https://your-project-id.web.app"
echo "  🔧 Backend: https://your-backend-url.run.app"
echo "  📚 API Docs: https://your-backend-url.run.app/docs"
echo ""

echo "💰 Estimated Costs:"
echo "  - Firebase Hosting: FREE (up to 10GB/month)"
echo "  - Google Cloud Run: ~$5-20/month (depending on usage)"
echo "  - Total: Very low cost, pay-per-use"
echo ""

print_status "Your system will be globally accessible to users worldwide!" 