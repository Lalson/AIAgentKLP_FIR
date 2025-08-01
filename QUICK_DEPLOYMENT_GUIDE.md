# 🚀 Quick Production Deployment Guide

## Prerequisites

1. **Docker & Docker Compose** installed
2. **Node.js** (for frontend build)
3. **Firebase CLI** (optional, for Firebase Hosting)

## Quick Deployment Steps

### 1. Prepare Environment

```bash
# Copy production environment template
cp production.env .env

# Edit .env file with your actual values
nano .env
```

**Key values to update in .env:**
- `FIREBASE_PROJECT_ID`: Your Firebase project ID
- `FIREBASE_API_KEY`: Your Firebase API key
- `ALLOWED_ORIGINS`: Your frontend domain(s)

### 2. Run Production Deployment

```bash
# Make deployment script executable
chmod +x deploy_production_complete.sh

# Run deployment (replace with your domain)
./deploy_production_complete.sh your-domain.com
```

### 3. Alternative: Manual Deployment

#### Backend Only:
```bash
# Build and start API with Docker Compose
docker-compose -f docker-compose.prod.yml up -d

# Test API
curl http://localhost:8000/health
```

#### Frontend Only:
```bash
# Build frontend
cd kerala-police-fir-webapp
npm install
npm run build

# Deploy to Firebase (if configured)
firebase deploy --only hosting
```

## Deployment Options

### Option 1: Local Production (Recommended for Testing)
- Uses Docker containers
- Includes Nginx reverse proxy
- Redis for caching
- All services on localhost

### Option 2: Firebase Hosting (Recommended for Production)
- Frontend: Firebase Hosting
- Backend: Google Cloud Run or similar
- Automatic SSL and CDN

### Option 3: VPS/Cloud Server
- Deploy to your own server
- Configure SSL certificates
- Set up monitoring

## Post-Deployment

### 1. Configure SSL (if using custom domain)
```bash
# Generate SSL certificates
./setup_ssl.py your-domain.com

# Update nginx configuration
nano nginx/nginx.conf
```

### 2. Set up Monitoring
```bash
# Check logs
docker-compose -f docker-compose.prod.yml logs -f

# Monitor resources
docker stats
```

### 3. Test the System
```bash
# Test API classification
curl -X POST http://localhost:8000/classify_fir \
  -H "Content-Type: application/json" \
  -d '{"text": "A person was caught driving under the influence of alcohol"}'

# Test frontend (if built locally)
open http://localhost:3000
```

## Troubleshooting

### Common Issues:

1. **Port already in use:**
   ```bash
   # Stop existing containers
   docker-compose -f docker-compose.prod.yml down
   ```

2. **Firebase not configured:**
   ```bash
   # Install Firebase CLI
   npm install -g firebase-tools
   firebase login
   ```

3. **SSL certificate issues:**
   ```bash
   # Use self-signed for testing
   openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
     -keyout nginx/ssl/key.pem \
     -out nginx/ssl/cert.pem
   ```

## Production Checklist

- [ ] Environment variables configured
- [ ] SSL certificates installed
- [ ] Domain configured
- [ ] Monitoring set up
- [ ] Backup strategy configured
- [ ] Security headers enabled
- [ ] Rate limiting configured
- [ ] Logging configured
- [ ] Health checks working
- [ ] Performance tested

## URLs After Deployment

- **API**: http://localhost:8000 (or your domain)
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **Frontend**: http://localhost:3000 (or Firebase URL)
- **Nginx**: http://localhost (port 80)

## Support

For issues, check:
1. Docker logs: `docker-compose -f docker-compose.prod.yml logs`
2. Application logs: `logs/app.log`
3. Nginx logs: `logs/nginx/` 