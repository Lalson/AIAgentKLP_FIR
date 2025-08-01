#!/bin/bash

# 🚀 Simple Production Deployment for Kerala Police FIR System
# This script creates a production-ready setup without heavy Docker builds

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${BLUE}🚀 Simple Production Deployment${NC}"
echo ""

# Step 1: Build Frontend for Production
echo -e "${BLUE}📦 Step 1: Building Frontend for Production${NC}"

cd kerala-police-fir-webapp

# Install dependencies
echo "Installing dependencies..."
npm install

# Build for production
echo "Building for production..."
npm run build

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Frontend built successfully!${NC}"
    echo "Production build is in: kerala-police-fir-webapp/build/"
else
    echo -e "${YELLOW}❌ Frontend build failed${NC}"
    exit 1
fi

cd ..

# Step 2: Create Production API Script
echo -e "${BLUE}🔧 Step 2: Creating Production API Script${NC}"

cat > run_production_api.sh << 'EOF'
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
    --no-reload
EOF

chmod +x run_production_api.sh
echo -e "${GREEN}✅ Production API script created${NC}"

# Step 3: Create PM2 Configuration (if available)
if command -v pm2 &> /dev/null; then
    echo -e "${BLUE}📋 Step 3: Creating PM2 Configuration${NC}"
    
    cat > ecosystem.config.js << 'EOF'
module.exports = {
  apps: [{
    name: 'kerala-police-fir-api',
    script: 'main.py',
    interpreter: 'python3',
    instances: 4,
    exec_mode: 'cluster',
    env: {
      ENVIRONMENT: 'production',
      LOG_LEVEL: 'INFO',
      WORKERS: 4
    },
    error_file: 'logs/err.log',
    out_file: 'logs/out.log',
    log_file: 'logs/combined.log',
    time: true,
    max_memory_restart: '1G',
    restart_delay: 4000,
    max_restarts: 10
  }]
}
EOF
    echo -e "${GREEN}✅ PM2 configuration created${NC}"
fi

# Step 4: Create Nginx Configuration
echo -e "${BLUE}🌐 Step 4: Creating Nginx Configuration${NC}"

mkdir -p nginx

cat > nginx/nginx.conf << 'EOF'
events {
    worker_connections 1024;
}

http {
    upstream fir_api {
        server 127.0.0.1:8000;
    }

    # Rate limiting
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;

    server {
        listen 80;
        server_name localhost;

        # API endpoints
        location /api/ {
            limit_req zone=api burst=20 nodelay;
            
            proxy_pass http://fir_api/;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            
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

        # Frontend
        location / {
            root /var/www/html;
            try_files $uri $uri/ /index.html;
            
            # Cache static assets
            location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
                expires 1y;
                add_header Cache-Control "public, immutable";
            }
        }
    }
}
EOF

echo -e "${GREEN}✅ Nginx configuration created${NC}"

# Step 5: Create Deployment Summary
echo -e "${BLUE}📊 Step 5: Deployment Summary${NC}"
echo ""

echo -e "${GREEN}🎉 Production Setup Complete!${NC}"
echo ""
echo "📁 Files Created:"
echo "  - run_production_api.sh (Production API runner)"
echo "  - ecosystem.config.js (PM2 configuration)"
echo "  - nginx/nginx.conf (Nginx configuration)"
echo "  - kerala-police-fir-webapp/build/ (Frontend build)"
echo ""

echo "🚀 To Start Production:"
echo ""
echo "Option 1: Direct Python (Simple)"
echo "  ./run_production_api.sh"
echo ""
echo "Option 2: PM2 (Recommended for production)"
echo "  pm2 start ecosystem.config.js"
echo "  pm2 status"
echo ""
echo "Option 3: Nginx (Full production)"
echo "  sudo cp nginx/nginx.conf /etc/nginx/nginx.conf"
echo "  sudo cp -r kerala-police-fir-webapp/build/* /var/www/html/"
echo "  sudo systemctl restart nginx"
echo "  ./run_production_api.sh"
echo ""

echo "🌐 URLs:"
echo "  - API: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - Frontend: http://localhost (if nginx configured)"
echo ""

echo "🧪 Test the API:"
echo "  curl -X POST http://localhost:8000/classify_fir \\"
echo "       -H \"Content-Type: application/json\" \\"
echo "       -d '{\"text\": \"A person was caught driving under the influence of alcohol\"}'"
echo ""

echo -e "${GREEN}✅ Production deployment setup completed!${NC}" 