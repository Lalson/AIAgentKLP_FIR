#!/bin/bash

# Kerala Police FIR Web App Deployment Script
# This script builds and deploys the web application to Firebase Hosting

set -e

echo "🚀 Starting deployment process..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    print_error "Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    print_error "npm is not installed. Please install npm first."
    exit 1
fi

# Check if Firebase CLI is installed
if ! command -v firebase &> /dev/null; then
    print_warning "Firebase CLI is not installed. Installing..."
    npm install -g firebase-tools
fi

# Check if .env.local exists
if [ ! -f ".env.local" ]; then
    print_warning ".env.local file not found. Creating from template..."
    if [ -f "env.example" ]; then
        cp env.example .env.local
        print_warning "Please update .env.local with your Firebase configuration before deploying."
        exit 1
    else
        print_error "env.example file not found. Please create .env.local manually."
        exit 1
    fi
fi

print_status "Installing dependencies..."
npm install

print_status "Running tests..."
npm test -- --watchAll=false --passWithNoTests

print_status "Building for production..."
npm run build

# Check if build was successful
if [ ! -d "build" ]; then
    print_error "Build failed. build directory not found."
    exit 1
fi

print_status "Checking Firebase project..."
if [ ! -f "firebase.json" ]; then
    print_warning "firebase.json not found. Initializing Firebase..."
    firebase init hosting --project default
fi

print_status "Deploying to Firebase Hosting..."
firebase deploy --only hosting

print_success "Deployment completed successfully!"
print_status "Your app should be available at: https://your-project-id.web.app"

echo ""
echo "📋 Deployment Summary:"
echo "✅ Dependencies installed"
echo "✅ Tests passed"
echo "✅ Production build created"
echo "✅ Deployed to Firebase Hosting"
echo ""
echo "🔗 Next steps:"
echo "1. Configure custom domain (optional)"
echo "2. Set up CI/CD pipeline"
echo "3. Monitor performance and analytics"
echo "4. Set up error tracking" 