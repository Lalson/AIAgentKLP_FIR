#!/bin/bash

# 🚀 Complete Deployment Script for Kerala Police FIR System
# This script deploys both frontend and backend

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🚀 Kerala Police FIR System - Complete Deployment${NC}"
echo ""

# Function to print status
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Step 1: Prepare backend for deployment
print_status "Step 1: Preparing backend for deployment"

# Create deployment directory
mkdir -p deploy_backend
cp main_cloud.py deploy_backend/main.py
cp requirements_cloud.txt deploy_backend/requirements.txt
cp railway.json deploy_backend/
cp README.md deploy_backend/

print_status "Backend files prepared"

# Step 2: Build frontend
print_status "Step 2: Building frontend"

cd kerala-police-fir-webapp
npm run build
cd ..

print_status "Frontend built successfully"

# Step 3: Deploy backend to Railway
print_status "Step 3: Deploying backend to Railway"

print_info "To deploy backend to Railway:"
echo ""
echo "1. Go to https://railway.app"
echo "2. Create a new project"
echo "3. Connect your GitHub repository"
echo "4. Set the root directory to: deploy_backend"
echo "5. Railway will automatically detect Python and deploy"
echo ""

# Step 4: Deploy frontend to Vercel
print_status "Step 4: Deploying frontend to Vercel"

print_info "To deploy frontend to Vercel:"
echo ""
echo "1. Go to https://vercel.com"
echo "2. Import your GitHub repository"
echo "3. Set the root directory to: kerala-police-fir-webapp"
echo "4. Vercel will automatically detect React and deploy"
echo ""

# Step 5: Update environment variables
print_status "Step 5: Environment Variables Setup"

print_info "After deployment, update these environment variables:"
echo ""
echo "Frontend (Vercel):"
echo "- REACT_APP_API_BASE_URL=https://your-backend-url.railway.app"
echo ""
echo "Backend (Railway):"
echo "- ENVIRONMENT=production"
echo "- LOG_LEVEL=INFO"
echo ""

# Step 6: Test deployment
print_status "Step 6: Testing Deployment"

print_info "After deployment, test these endpoints:"
echo ""
echo "Backend Health Check:"
echo "curl https://your-backend-url.railway.app/health"
echo ""
echo "Frontend:"
echo "Visit: https://your-frontend-url.vercel.app"
echo ""

# Step 7: Alternative deployment options
print_status "Step 7: Alternative Deployment Options"

echo ""
echo "If Railway/Vercel doesn't work, try these alternatives:"
echo ""
echo "Backend Options:"
echo "- Render: https://render.com"
echo "- Heroku: https://heroku.com"
echo "- Google Cloud Run: https://cloud.google.com/run"
echo ""
echo "Frontend Options:"
echo "- Netlify: https://netlify.com"
echo "- Firebase Hosting: https://firebase.google.com/hosting"
echo "- GitHub Pages: https://pages.github.com"
echo ""

print_status "Deployment script completed!"
echo ""
print_info "Next steps:"
echo "1. Deploy backend to Railway"
echo "2. Deploy frontend to Vercel"
echo "3. Update environment variables"
echo "4. Test the complete system"
echo ""

print_status "Your AI Agent will be live and accessible globally! 🚀" 