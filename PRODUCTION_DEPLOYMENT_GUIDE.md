# 🚀 Production Deployment Guide

Complete guide for deploying the Kerala Police FIR Classification API with Firebase integration to production.

## 📋 Prerequisites

- ✅ Firebase project configured (see `FIREBASE_SETUP_GUIDE.md`)
- ✅ Service account key generated
- ✅ Domain name and SSL certificate (for production)
- ✅ Server/cloud infrastructure ready

## 🏗️ Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Load Balancer │    │   FastAPI       │
│   (React/Flutter│◄──►│   (Nginx)       │◄──►│   Application   │
│   App)          │    │                 │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                       │
                                                       ▼
                                              ┌─────────────────┐
                                              │   Firebase      │
                                              │   Firestore     │
                                              │   + Auth        │
                                              └─────────────────┘
```

## 🔧 Step 1: Server Setup

### 1.1 Choose Your Infrastructure

#### Option A: Google Cloud Run (Recommended)
```bash
# Deploy to Google Cloud Run
gcloud run deploy kerala-police-fir-api \
  --source . \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated \
  --set-env-vars FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json
```

#### Option B: Docker on VPS
```bash
# Pull and run the Docker image
docker pull your-registry/kerala-police-fir-api:latest
docker run -d \
  --name fir-api \
  -p 8000:8000 \
  -v /path/to/firebase-service-account.json:/app/firebase-service-account.json \
  -e FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json \
  your-registry/kerala-police-fir-api:latest
```

#### Option C: Kubernetes
```yaml
# k8s-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: kerala-police-fir-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: fir-api
  template:
    metadata:
      labels:
        app: fir-api
    spec:
      containers:
      - name: fir-api
        image: your-registry/kerala-police-fir-api:latest
        ports:
        - containerPort: 8000
        env:
        - name: FIREBASE_SERVICE_ACCOUNT_PATH
          value: "/app/firebase-service-account.json"
        volumeMounts:
        - name: firebase-key
          mountPath: /app/firebase-service-account.json
          subPath: firebase-service-account.json
      volumes:
      - name: firebase-key
        secret:
          secretName: firebase-service-account
```

### 1.2 Update Dockerfile for Production

```dockerfile
FROM python:3.12-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV MODEL_CACHE_DIR=/app/models
ENV FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install spaCy model
RUN python -m spacy download en_core_web_sm

# Copy application code
COPY . .

# Create models directory
RUN mkdir -p /app/models

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash app && \
    chown -R app:app /app
USER app

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

## 🔐 Step 2: Environment Configuration

### 2.1 Production Environment Variables

Create a `.env.production` file:

```bash
# Firebase Configuration
FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json
FIREBASE_PROJECT_ID=your-production-project-id

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
WORKERS=4

# Security
CORS_ORIGINS=https://your-frontend-domain.com,https://admin.keralapolice.gov.in
RATE_LIMIT_PER_MINUTE=100

# Monitoring
LOG_LEVEL=INFO
ENABLE_METRICS=true

# Optional: Redis for caching
REDIS_URL=redis://localhost:6379
```

### 2.2 Secrets Management

#### Using Kubernetes Secrets
```bash
# Create secret for Firebase service account
kubectl create secret generic firebase-service-account \
  --from-file=firebase-service-account.json=./firebase-service-account.json

# Create secret for environment variables
kubectl create secret generic fir-api-secrets \
  --from-literal=FIREBASE_PROJECT_ID=your-project-id \
  --from-literal=API_KEY=your-api-key
```

#### Using Docker Secrets
```bash
# Create Docker secret
docker secret create firebase-service-account ./firebase-service-account.json
```

## 🌐 Step 3: Load Balancer & SSL Setup

### 3.1 Nginx Configuration

```nginx
# /etc/nginx/sites-available/kerala-police-fir-api
upstream fir_api {
    server 127.0.0.1:8000;
    server 127.0.0.1:8001;
    server 127.0.0.1:8002;
    server 127.0.0.1:8003;
}

server {
    listen 80;
    server_name api.keralapolice.gov.in;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.keralapolice.gov.in;

    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/api.keralapolice.gov.in/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.keralapolice.gov.in/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512:ECDHE-RSA-AES256-GCM-SHA384:DHE-RSA-AES256-GCM-SHA384;
    ssl_prefer_server_ciphers off;

    # Security Headers
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header X-XSS-Protection "1; mode=block";
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;

    # Rate Limiting
    limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;
    limit_req zone=api burst=20 nodelay;

    # CORS Headers
    add_header Access-Control-Allow-Origin "https://keralapolice.gov.in" always;
    add_header Access-Control-Allow-Methods "GET, POST, PUT, DELETE, OPTIONS" always;
    add_header Access-Control-Allow-Headers "Authorization, Content-Type" always;

    location / {
        proxy_pass http://fir_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts
        proxy_connect_timeout 30s;
        proxy_send_timeout 30s;
        proxy_read_timeout 30s;
    }

    # Health check endpoint
    location /health {
        proxy_pass http://fir_api;
        access_log off;
    }

    # API documentation
    location /docs {
        proxy_pass http://fir_api;
        auth_basic "Admin Area";
        auth_basic_user_file /etc/nginx/.htpasswd;
    }
}
```

### 3.2 SSL Certificate Setup

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Obtain SSL certificate
sudo certbot --nginx -d api.keralapolice.gov.in

# Set up auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## 📊 Step 4: Monitoring & Logging

### 4.1 Application Monitoring

Add monitoring to your FastAPI app:

```python
# monitoring.py
import time
import logging
from fastapi import Request
from prometheus_client import Counter, Histogram, generate_latest

# Metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'HTTP request duration')

# Middleware for monitoring
@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    start_time = time.time()
    
    response = await call_next(request)
    
    duration = time.time() - start_time
    REQUEST_DURATION.observe(duration)
    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=request.url.path,
        status=response.status_code
    ).inc()
    
    return response

@app.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type="text/plain")
```

### 4.2 Logging Configuration

```python
# logging_config.py
import logging.config

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        },
        "json": {
            "format": '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}'
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "default",
            "level": "INFO"
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "filename": "/var/log/fir-api/app.log",
            "maxBytes": 10485760,  # 10MB
            "backupCount": 5,
            "formatter": "json",
            "level": "INFO"
        }
    },
    "loggers": {
        "": {
            "handlers": ["console", "file"],
            "level": "INFO"
        }
    }
}

logging.config.dictConfig(LOGGING_CONFIG)
```

### 4.3 Prometheus & Grafana Setup

```yaml
# docker-compose.monitoring.yml
version: '3.8'
services:
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana-storage:/var/lib/grafana

volumes:
  grafana-storage:
```

## 🔒 Step 5: Security Hardening

### 5.1 Rate Limiting

```python
# rate_limiting.py
from fastapi import HTTPException, Request
import time
from collections import defaultdict
import asyncio

class RateLimiter:
    def __init__(self, requests_per_minute: int = 60):
        self.requests_per_minute = requests_per_minute
        self.requests = defaultdict(list)
    
    async def check_rate_limit(self, request: Request):
        client_ip = request.client.host
        now = time.time()
        
        # Clean old requests
        self.requests[client_ip] = [
            req_time for req_time in self.requests[client_ip]
            if now - req_time < 60
        ]
        
        # Check rate limit
        if len(self.requests[client_ip]) >= self.requests_per_minute:
            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded. Please try again later."
            )
        
        # Add current request
        self.requests[client_ip].append(now)

rate_limiter = RateLimiter(requests_per_minute=60)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    await rate_limiter.check_rate_limit(request)
    return await call_next(request)
```

### 5.2 Input Validation

```python
# validation.py
from pydantic import validator
import re

class FIRInferenceRequest(BaseModel):
    text: str = Field(..., min_length=10, max_length=2000)
    
    @validator('text')
    def validate_text(cls, v):
        # Check for SQL injection patterns
        sql_patterns = [
            r'(\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER)\b)',
            r'(\b(UNION|EXEC|EXECUTE|SCRIPT)\b)',
            r'(\b(OR|AND)\s+\d+\s*=\s*\d+)',
        ]
        
        for pattern in sql_patterns:
            if re.search(pattern, v, re.IGNORECASE):
                raise ValueError("Invalid input detected")
        
        return v
```

## 🚀 Step 6: Deployment Scripts

### 6.1 Automated Deployment

```bash
#!/bin/bash
# deploy.sh

set -e

echo "🚀 Starting deployment..."

# Build Docker image
echo "📦 Building Docker image..."
docker build -t kerala-police-fir-api:latest .

# Run tests
echo "🧪 Running tests..."
python test_production_features.py

# Deploy to production
echo "🌐 Deploying to production..."
docker-compose -f docker-compose.prod.yml up -d

# Health check
echo "🏥 Performing health check..."
sleep 30
curl -f http://localhost:8000/health || exit 1

echo "✅ Deployment completed successfully!"
```

### 6.2 Docker Compose for Production

```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  fir-api:
    build: .
    image: kerala-police-fir-api:latest
    container_name: fir-api
    restart: unless-stopped
    ports:
      - "8000:8000"
    environment:
      - FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json
      - FIREBASE_PROJECT_ID=${FIREBASE_PROJECT_ID}
      - LOG_LEVEL=INFO
    volumes:
      - ./firebase-service-account.json:/app/firebase-service-account.json:ro
      - ./logs:/var/log/fir-api
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  nginx:
    image: nginx:alpine
    container_name: fir-api-nginx
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/ssl:ro
    depends_on:
      - fir-api

  redis:
    image: redis:alpine
    container_name: fir-api-redis
    restart: unless-stopped
    volumes:
      - redis-data:/data

volumes:
  redis-data:
```

## 📈 Step 7: Performance Optimization

### 7.1 Caching Strategy

```python
# caching.py
import redis
import json
from functools import wraps

redis_client = redis.Redis.from_url(os.getenv('REDIS_URL', 'redis://localhost:6379'))

def cache_result(expire_time: int = 3600):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # Create cache key
            cache_key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            
            # Try to get from cache
            cached_result = redis_client.get(cache_key)
            if cached_result:
                return json.loads(cached_result)
            
            # Execute function and cache result
            result = await func(*args, **kwargs)
            redis_client.setex(cache_key, expire_time, json.dumps(result))
            
            return result
        return wrapper
    return decorator

@app.get("/analytics")
@cache_result(expire_time=1800)  # Cache for 30 minutes
async def get_analytics():
    return firestore_db.get_analytics()
```

### 7.2 Database Optimization

```python
# database_optimization.py
from firebase_config import FirestoreDB

class OptimizedFirestoreDB(FirestoreDB):
    def __init__(self):
        super().__init__()
        self._cache = {}
    
    def search_firs(self, **kwargs):
        # Add caching for frequent searches
        cache_key = hash(str(kwargs))
        if cache_key in self._cache:
            return self._cache[cache_key]
        
        result = super().search_firs(**kwargs)
        self._cache[cache_key] = result
        return result
```

## 🔄 Step 8: Backup & Recovery

### 8.1 Automated Backups

```bash
#!/bin/bash
# backup.sh

# Backup Firestore data
gcloud firestore export gs://your-backup-bucket/fir-data-$(date +%Y%m%d) \
  --project=your-project-id

# Backup configuration files
tar -czf config-backup-$(date +%Y%m%d).tar.gz \
  firebase-service-account.json \
  nginx.conf \
  docker-compose.prod.yml

# Upload to cloud storage
gsutil cp config-backup-$(date +%Y%m%d).tar.gz gs://your-backup-bucket/
```

### 8.2 Recovery Procedures

```bash
#!/bin/bash
# restore.sh

# Restore Firestore data
gcloud firestore import gs://your-backup-bucket/fir-data-20231201 \
  --project=your-project-id

# Restore configuration
gsutil cp gs://your-backup-bucket/config-backup-20231201.tar.gz .
tar -xzf config-backup-20231201.tar.gz
```

## 📋 Step 9: Post-Deployment Checklist

- [ ] ✅ SSL certificate installed and working
- [ ] ✅ Health checks passing
- [ ] ✅ Authentication working with real Firebase tokens
- [ ] ✅ Firestore security rules configured
- [ ] ✅ Rate limiting enabled
- [ ] ✅ Monitoring and alerting set up
- [ ] ✅ Logs being collected
- [ ] ✅ Backups configured
- [ ] ✅ Performance metrics being tracked
- [ ] ✅ Error handling tested
- [ ] ✅ CORS configured for frontend
- [ ] ✅ API documentation accessible
- [ ] ✅ Load testing completed

## 🎯 Step 10: Go-Live Checklist

### Pre-Launch
- [ ] ✅ All tests passing
- [ ] ✅ Security audit completed
- [ ] ✅ Performance benchmarks met
- [ ] ✅ Documentation updated
- [ ] ✅ Team trained on monitoring

### Launch Day
- [ ] ✅ Deploy to production
- [ ] ✅ Verify all endpoints working
- [ ] ✅ Test with real Firebase tokens
- [ ] ✅ Monitor error rates
- [ ] ✅ Check performance metrics

### Post-Launch
- [ ] ✅ Monitor for 24 hours
- [ ] ✅ Address any issues
- [ ] ✅ Update stakeholders
- [ ] ✅ Plan next iteration

---

**🎉 Congratulations!** Your Kerala Police FIR Classification API is now deployed to production with enterprise-grade features including authentication, monitoring, and security. 