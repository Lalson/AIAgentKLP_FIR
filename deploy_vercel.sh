#!/bin/bash

# 🚀 Simple Vercel Deployment Script
# This script deploys your app to Vercel for global access

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}🚀 Deploying to Vercel for Global Access${NC}"
echo ""

# Step 1: Check if Vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo -e "${YELLOW}⚠️  Vercel CLI not found. Installing...${NC}"
    npm install -g vercel
    echo -e "${GREEN}✅ Vercel CLI installed${NC}"
else
    echo -e "${GREEN}✅ Vercel CLI is installed${NC}"
fi

echo ""

# Step 2: Build frontend
echo -e "${BLUE}📦 Step 1: Building Frontend${NC}"
cd kerala-police-fir-webapp

echo "Installing dependencies..."
npm install

echo "Building for production..."
npm run build

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Frontend built successfully!${NC}"
else
    echo -e "${YELLOW}❌ Frontend build failed${NC}"
    exit 1
fi

cd ..

echo ""

# Step 3: Deploy to Vercel
echo -e "${BLUE}🌐 Step 2: Deploying to Vercel${NC}"

echo "Starting Vercel deployment..."
echo "This will open your browser for authentication if needed."
echo ""

# Deploy to Vercel
vercel --prod

echo ""
echo -e "${GREEN}🎉 Deployment Complete!${NC}"
echo ""
echo "🌍 Your app is now globally accessible!"
echo ""
echo "📊 Next Steps:"
echo "1. Check the URLs provided by Vercel"
echo "2. Test your app from different locations"
echo "3. Share the URL with users worldwide"
echo ""
echo "🔗 Your app URLs will be something like:"
echo "   - Frontend: https://your-app.vercel.app"
echo "   - API: https://your-app.vercel.app/api"
echo "   - API Docs: https://your-app.vercel.app/api/docs"
echo ""
echo -e "${GREEN}✅ Global deployment successful!${NC}" 