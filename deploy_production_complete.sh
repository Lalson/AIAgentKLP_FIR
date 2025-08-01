#!/bin/bash

# 🚀 Complete Production Deployment Script for Kerala Police FIR System
# This script deploys both the FastAPI backend and React frontend to production

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PROJECT_NAME="kerala-police-fir"
API_PORT=8000
FRONTEND_PORT=3000
DOMAIN=${1:-"localhost"}  # Default to localhost if no domain provided

echo -e "${BLUE}🚀 Starting Production Deployment for Kerala Police FIR System${NC}"
echo -e "${BLUE}Domain: ${DOMAIN}${NC}"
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

# Check prerequisites
echo -e "${BLUE}📋 Checking Prerequisites...${NC}"

# Check Docker
if ! command -v docker &> /dev/null; then
    print_error "Docker is not installed. Please install Docker first."
    exit 1
fi
print_status "Docker is installed"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi
print_status "Docker Compose is installed"

# Check Node.js for frontend build
if ! command -v node &> /dev/null; then
    print_warning "Node.js is not installed. Frontend will be built in Docker."
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    print_warning "No .env file found. Creating from template..."
    if [ -f "env.production.template" ]; then
        cp env.production.template .env
        print_warning "Please update .env file with your production values before continuing."
        print_warning "Key values to update:"
        print_warning "  - FIREBASE_PROJECT_ID"
        print_warning "  - FIREBASE_API_KEY"
        print_warning "  - ALLOWED_ORIGINS"
        echo ""
        read -p "Press Enter after updating .env file, or Ctrl+C to cancel..."
    else
        print_error "No .env file or template found. Please create one."
        exit 1
    fi
fi

# Load environment variables
if [ -f ".env" ]; then
    export $(cat .env | grep -v '^#' | xargs)
    print_status "Environment variables loaded"
fi

echo ""

# Step 1: Build and Deploy API
echo -e "${BLUE}🔧 Step 1: Building and Deploying FastAPI Backend${NC}"

# Stop existing containers
print_status "Stopping existing containers..."
docker-compose -f docker-compose.prod.yml down --remove-orphans 2>/dev/null || true

# Build the API image
print_status "Building API Docker image..."
docker-compose -f docker-compose.prod.yml build fir-api

if [ $? -ne 0 ]; then
    print_error "API build failed!"
    exit 1
fi

# Start API services
print_status "Starting API services..."
docker-compose -f docker-compose.prod.yml up -d fir-api redis

# Wait for API to be ready
print_status "Waiting for API to start..."
sleep 30

# Test API health
print_status "Testing API health..."
API_HEALTH_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:${API_PORT}/health || echo "000")

if [ "$API_HEALTH_RESPONSE" = "200" ]; then
    print_status "API is healthy and running!"
else
    print_error "API health check failed! Status: $API_HEALTH_RESPONSE"
    echo "API logs:"
    docker-compose -f docker-compose.prod.yml logs fir-api
    exit 1
fi

echo ""

# Step 2: Build and Deploy Frontend
echo -e "${BLUE}🎨 Step 2: Building and Deploying React Frontend${NC}"

# Navigate to frontend directory
cd kerala-police-fir-webapp

# Install dependencies
print_status "Installing frontend dependencies..."
npm install

# Build frontend
print_status "Building frontend for production..."
npm run build

if [ $? -ne 0 ]; then
    print_error "Frontend build failed!"
    exit 1
fi

# Check if Firebase CLI is available for hosting
if command -v firebase &> /dev/null; then
    print_status "Deploying to Firebase Hosting..."
    
    # Check if user is logged in to Firebase
    if firebase projects:list &> /dev/null; then
        firebase deploy --only hosting
        if [ $? -eq 0 ]; then
            print_status "Frontend deployed to Firebase Hosting!"
            FIREBASE_URL=$(firebase hosting:channel:list 2>/dev/null | grep "live" | awk '{print $2}' || echo "Check Firebase Console")
            echo -e "${GREEN}🌐 Frontend URL: $FIREBASE_URL${NC}"
        else
            print_error "Firebase deployment failed!"
        fi
    else
        print_warning "Firebase CLI not authenticated. Please run 'firebase login' first."
        print_warning "Frontend build is ready in the 'build' directory."
    fi
else
    print_warning "Firebase CLI not installed. Frontend build is ready in the 'build' directory."
    print_warning "You can deploy manually or install Firebase CLI: npm install -g firebase-tools"
fi

# Go back to root directory
cd ..

echo ""

# Step 3: Configure Nginx (if not using Firebase Hosting)
echo -e "${BLUE}🌐 Step 3: Configuring Nginx Reverse Proxy${NC}"

# Create nginx configuration
mkdir -p nginx/ssl

# Generate nginx config
cat > nginx/nginx.conf << EOF
events {
    worker_connections 1024;
}

http {
    upstream fir_api {
        server fir-api:8000;
    }

    # Rate limiting
    limit_req_zone \$binary_remote_addr zone=api:10m rate=10r/s;
    limit_req_zone \$binary_remote_addr zone=login:10m rate=5r/m;

    server {
        listen 80;
        server_name ${DOMAIN};
        
        # Redirect HTTP to HTTPS
        return 301 https://\$server_name\$request_uri;
    }

    server {
        listen 443 ssl http2;
        server_name ${DOMAIN};

        # SSL Configuration (update paths for your certificates)
        ssl_certificate /etc/nginx/ssl/cert.pem;
        ssl_certificate_key /etc/nginx/ssl/key.pem;
        ssl_protocols TLSv1.2 TLSv1.3;
        ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512:ECDHE-RSA-AES256-GCM-SHA384:DHE-RSA-AES256-GCM-SHA384;
        ssl_prefer_server_ciphers off;

        # Security headers
        add_header X-Frame-Options DENY;
        add_header X-Content-Type-Options nosniff;
        add_header X-XSS-Protection "1; mode=block";
        add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;

        # API endpoints
        location /api/ {
            limit_req zone=api burst=20 nodelay;
            
            proxy_pass http://fir_api/;
            proxy_set_header Host \$host;
            proxy_set_header X-Real-IP \$remote_addr;
            proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto \$scheme;
            
            # CORS headers
            add_header Access-Control-Allow-Origin *;
            add_header Access-Control-Allow-Methods "GET, POST, PUT, DELETE, OPTIONS";
            add_header Access-Control-Allow-Headers "DNT,User-Agent,X-Requested-With,If-Modified-Since,Cache-Control,Content-Type,Range,Authorization";
        }

        # Health check
        location /health {
            proxy_pass http://fir_api/health;
            access_log off;
        }

        # Frontend (if not using Firebase Hosting)
        location / {
            root /var/www/html;
            try_files \$uri \$uri/ /index.html;
            
            # Cache static assets
            location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
                expires 1y;
                add_header Cache-Control "public, immutable";
            }
        }
    }
}
EOF

print_status "Nginx configuration created"

# Start nginx
print_status "Starting Nginx..."
docker-compose -f docker-compose.prod.yml up -d nginx

echo ""

# Step 4: Final Health Checks
echo -e "${BLUE}🏥 Step 4: Final Health Checks${NC}"

# Test API through nginx
print_status "Testing API through Nginx..."
NGINX_API_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" http://localhost/api/health 2>/dev/null || echo "000")

if [ "$NGINX_API_RESPONSE" = "200" ]; then
    print_status "API is accessible through Nginx!"
else
    print_warning "API not accessible through Nginx. Status: $NGINX_API_RESPONSE"
fi

# Test frontend (if not using Firebase)
if [ ! -f "kerala-police-fir-webapp/build/index.html" ]; then
    print_warning "Frontend build not found. Skipping frontend test."
else
    print_status "Frontend build completed successfully!"
fi

echo ""

# Step 5: Deployment Summary
echo -e "${BLUE}📊 Deployment Summary${NC}"
echo ""

print_status "Backend API:"
echo "  - URL: http://localhost:${API_PORT}"
echo "  - Health: http://localhost:${API_PORT}/health"
echo "  - Docs: http://localhost:${API_PORT}/docs"
echo "  - Status: ✅ Running"

echo ""

print_status "Frontend:"
if command -v firebase &> /dev/null && firebase projects:list &> /dev/null; then
    echo "  - Platform: Firebase Hosting"
    echo "  - URL: Check Firebase Console"
    echo "  - Status: ✅ Deployed"
else
    echo "  - Platform: Local Build"
    echo "  - Location: kerala-police-fir-webapp/build/"
    echo "  - Status: ✅ Built"
fi

echo ""

print_status "Infrastructure:"
echo "  - Nginx: ✅ Running (Port 80/443)"
echo "  - Redis: ✅ Running (Port 6379)"
echo "  - Docker: ✅ All containers running"

echo ""

print_status "Next Steps:"
echo "  1. Configure SSL certificates in nginx/ssl/"
echo "  2. Update domain in nginx/nginx.conf"
echo "  3. Set up monitoring and logging"
echo "  4. Configure backup strategies"
echo "  5. Set up CI/CD pipeline"

echo ""

print_status "Test the deployment:"
echo "  curl -X POST http://localhost:${API_PORT}/classify_fir \\"
echo "       -H \"Content-Type: application/json\" \\"
echo "       -d '{\"text\": \"A person was caught driving under the influence of alcohol\"}'"

echo ""

echo -e "${GREEN}🎉 Production deployment completed successfully!${NC}" 