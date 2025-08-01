# 🚀 Production Deployment Guide

## Kerala Police FIR Classification API - Production Setup

This guide covers the complete production deployment of the Kerala Police FIR Classification API with monitoring, SSL, and scaling capabilities.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Quick Start](#quick-start)
3. [Production Deployment](#production-deployment)
4. [SSL Configuration](#ssl-configuration)
5. [Monitoring & Logging](#monitoring--logging)
6. [Scaling & Performance](#scaling--performance)
7. [Security Hardening](#security-hardening)
8. [Backup & Recovery](#backup--recovery)
9. [Troubleshooting](#troubleshooting)

## 🔧 Prerequisites

### Required Software
- **Docker** (v20.10+) and **Docker Compose** (v2.0+)
- **OpenSSL** (for SSL certificate generation)
- **Python 3.12+** (for deployment scripts)

### Required Accounts
- **Firebase Project** with Authentication and Firestore enabled
- **Domain name** (for production SSL certificates)

### System Requirements
- **CPU**: 4+ cores recommended
- **RAM**: 8GB+ recommended
- **Storage**: 50GB+ available space
- **Network**: Stable internet connection

## ⚡ Quick Start

### 1. Clone and Setup
```bash
git clone <repository-url>
cd kerala-police-fir-api
```

### 2. Configure Environment
```bash
# Copy production environment template
cp env.production.template .env

# Edit with your actual values
nano .env
```

### 3. Setup Firebase
```bash
# Follow Firebase setup guide
python FIREBASE_SETUP_GUIDE.md
```

### 4. Deploy to Production
```bash
# Run automated deployment
python deploy_production.py
```

## 🚀 Production Deployment

### Automated Deployment
The easiest way to deploy is using the automated script:

```bash
python deploy_production.py
```

This script will:
- ✅ Validate environment configuration
- ✅ Check Firebase credentials
- ✅ Generate SSL certificates
- ✅ Build Docker images
- ✅ Deploy all services
- ✅ Verify deployment health

### Manual Deployment
If you prefer manual deployment:

```bash
# 1. Generate SSL certificates
python setup_ssl.py

# 2. Build and start services
docker-compose -f docker-compose.prod.yml up -d --build

# 3. Check service status
docker-compose -f docker-compose.prod.yml ps
```

### Service Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Nginx (SSL)   │───▶│  FastAPI App    │───▶│   Firestore     │
│   Port 80/443   │    │   Port 8000     │    │   Database      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   SSL/TLS       │    │   Redis Cache   │    │   Log Files     │
│   Termination   │    │   Port 6379     │    │   /logs/        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🔐 SSL Configuration

### Development (Self-Signed)
```bash
python setup_ssl.py
```

### Production (Let's Encrypt)
```bash
# Install Certbot
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d your-domain.com

# Setup auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

### Production (Commercial CA)
1. Purchase SSL certificate from trusted CA
2. Download certificate files
3. Update nginx configuration:
```nginx
ssl_certificate /path/to/your/certificate.crt;
ssl_certificate_key /path/to/your/private.key;
```

## 📊 Monitoring & Logging

### Log Files
- **Application Logs**: `logs/app.log`
- **Error Logs**: `logs/error.log`
- **Access Logs**: `logs/access.log`
- **Security Logs**: `logs/security.log`

### Real-time Monitoring
```bash
# View all logs
docker-compose -f docker-compose.prod.yml logs -f

# View specific service logs
docker-compose -f docker-compose.prod.yml logs -f fir-api

# View application logs
tail -f logs/app.log

# View error logs
tail -f logs/error.log
```

### Health Checks
```bash
# API Health
curl https://your-domain.com/health

# Docker Health
docker-compose -f docker-compose.prod.yml ps
```

### Performance Monitoring
The application includes built-in performance monitoring:
- Request response times
- Model inference times
- Database query performance
- Memory and CPU usage

## ⚡ Scaling & Performance

### Horizontal Scaling
Add more API instances:

```yaml
# docker-compose.prod.yml
services:
  fir-api:
    deploy:
      replicas: 3  # Run 3 instances
```

### Load Balancing
Nginx automatically load balances between instances:
```nginx
upstream fir_api {
    least_conn;
    server fir-api:8000 max_fails=3 fail_timeout=30s;
    server fir-api-2:8000 max_fails=3 fail_timeout=30s;
    server fir-api-3:8000 max_fails=3 fail_timeout=30s;
}
```

### Caching
Redis provides caching for:
- Model predictions
- Search results
- Analytics data

### Performance Optimization
- **Gzip Compression**: Enabled for all responses
- **Connection Pooling**: Optimized database connections
- **Model Caching**: Pre-loaded ML models
- **Rate Limiting**: Configurable per endpoint

## 🔒 Security Hardening

### Network Security
- **HTTPS Only**: All traffic encrypted
- **Security Headers**: HSTS, CSP, X-Frame-Options
- **Rate Limiting**: Prevents abuse
- **CORS Configuration**: Restrict origins

### Application Security
- **Input Validation**: Pydantic models
- **Authentication**: Firebase Auth required
- **Error Handling**: No sensitive data in errors
- **Logging**: Security events logged

### Container Security
- **Non-root User**: Application runs as appuser
- **Read-only Filesystem**: Where possible
- **Resource Limits**: CPU and memory limits
- **Health Checks**: Automatic failure detection

## 💾 Backup & Recovery

### Automated Backups
```bash
# Setup automated backups
python setup_backups.py

# Manual backup
python backup_data.py
```

### Backup Strategy
- **Daily Backups**: Full system backup
- **Weekly Backups**: Long-term retention
- **Point-in-time Recovery**: Available for 30 days

### Recovery Procedures
```bash
# Restore from backup
python restore_backup.py --backup-id <backup-id>

# Emergency recovery
python emergency_recovery.py
```

## 🛠️ Management Commands

### Service Management
```bash
# Start services
docker-compose -f docker-compose.prod.yml up -d

# Stop services
docker-compose -f docker-compose.prod.yml down

# Restart services
docker-compose -f docker-compose.prod.yml restart

# Update services
docker-compose -f docker-compose.prod.yml up -d --build
```

### Log Management
```bash
# View logs
docker-compose -f docker-compose.prod.yml logs -f

# Rotate logs
python rotate_logs.py

# Clean old logs
python clean_logs.py --days 30
```

### Monitoring
```bash
# Check system health
python health_check.py

# Performance metrics
python performance_report.py

# Security audit
python security_audit.py
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Services Not Starting
```bash
# Check logs
docker-compose -f docker-compose.prod.yml logs

# Check resource usage
docker stats

# Restart services
docker-compose -f docker-compose.prod.yml restart
```

#### 2. SSL Certificate Issues
```bash
# Regenerate certificates
python setup_ssl.py

# Check certificate validity
openssl x509 -in nginx/ssl/cert.pem -text -noout
```

#### 3. Firebase Connection Issues
```bash
# Test Firebase connection
python test_firebase_connection.py

# Check credentials
ls -la .firebase/
```

#### 4. Performance Issues
```bash
# Check resource usage
docker stats

# Monitor logs
tail -f logs/app.log

# Performance analysis
python performance_analysis.py
```

### Emergency Procedures

#### Complete System Restart
```bash
# Stop all services
docker-compose -f docker-compose.prod.yml down

# Clean up
docker system prune -f

# Restart
docker-compose -f docker-compose.prod.yml up -d
```

#### Data Recovery
```bash
# Restore from latest backup
python restore_backup.py --latest

# Verify data integrity
python verify_data.py
```

## 📞 Support

### Documentation
- [API Documentation](https://your-domain.com/docs)
- [Firebase Setup Guide](FIREBASE_SETUP_GUIDE.md)
- [Development Guide](README.md)

### Monitoring Dashboard
- **Health Status**: https://your-domain.com/health
- **API Documentation**: https://your-domain.com/docs
- **Analytics**: https://your-domain.com/analytics

### Contact
- **Technical Support**: tech-support@keralapolice.gov.in
- **Emergency**: +91-XXX-XXX-XXXX
- **Documentation**: [Internal Wiki Link]

---

## 🎉 Success Checklist

Before going live, ensure:

- [ ] All tests passing: `python test_with_firebase.py`
- [ ] SSL certificates configured and valid
- [ ] Firebase credentials properly set up
- [ ] Monitoring and logging working
- [ ] Backup procedures tested
- [ ] Security audit completed
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Team trained on management procedures

**Congratulations! Your Kerala Police FIR API is now production-ready! 🚀** 