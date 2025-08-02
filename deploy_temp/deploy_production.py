#!/usr/bin/env python3
"""
Production Deployment Script for Kerala Police FIR API
This script handles the complete production deployment process.
"""

import os
import subprocess
import sys
import time
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_docker():
    """Check if Docker and Docker Compose are installed"""
    try:
        subprocess.run(["docker", "--version"], check=True, capture_output=True)
        subprocess.run(["docker-compose", "--version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def check_environment():
    """Check if all required environment variables are set"""
    required_vars = [
        "FIREBASE_PROJECT_ID",
        "FIREBASE_API_KEY",
        "FIREBASE_SERVICE_ACCOUNT_PATH"
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please check your .env file and ensure all variables are set.")
        return False
    
    return True

def check_firebase_credentials():
    """Check if Firebase credentials file exists"""
    cred_path = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")
    if not Path(cred_path).exists():
        print(f"❌ Firebase credentials file not found: {cred_path}")
        print("Please ensure your Firebase service account key is properly configured.")
        return False
    
    return True

def check_ssl_certificates():
    """Check if SSL certificates exist"""
    cert_file = Path("nginx/ssl/cert.pem")
    key_file = Path("nginx/ssl/key.pem")
    
    if not cert_file.exists() or not key_file.exists():
        print("⚠️  SSL certificates not found. Generating self-signed certificates...")
        try:
            subprocess.run([sys.executable, "setup_ssl.py"], check=True)
        except subprocess.CalledProcessError:
            print("❌ Failed to generate SSL certificates.")
            return False
    
    return True

def build_and_deploy():
    """Build and deploy the application"""
    print("🚀 Building and deploying the application...")
    
    try:
        # Build the Docker images
        print("📦 Building Docker images...")
        subprocess.run([
            "docker-compose", "-f", "docker-compose.prod.yml", "build"
        ], check=True)
        
        # Start the services
        print("🚀 Starting production services...")
        subprocess.run([
            "docker-compose", "-f", "docker-compose.prod.yml", "up", "-d"
        ], check=True)
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Deployment failed: {e}")
        return False

def wait_for_services():
    """Wait for services to be ready"""
    print("⏳ Waiting for services to be ready...")
    
    max_attempts = 30
    attempt = 0
    
    while attempt < max_attempts:
        try:
            # Check if the API is responding
            result = subprocess.run([
                "curl", "-f", "-s", "http://localhost:8000/health"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✅ API is ready!")
                return True
        except:
            pass
        
        attempt += 1
        time.sleep(2)
        print(f"   Attempt {attempt}/{max_attempts}...")
    
    print("❌ Services failed to start within expected time.")
    return False

def check_ssl_access():
    """Check if HTTPS is working"""
    print("🔐 Testing HTTPS access...")
    
    try:
        # Test HTTPS (ignore certificate warnings for self-signed)
        result = subprocess.run([
            "curl", "-k", "-f", "-s", "https://localhost/health"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ HTTPS is working!")
            return True
        else:
            print("❌ HTTPS test failed.")
            return False
    except Exception as e:
        print(f"❌ HTTPS test error: {e}")
        return False

def show_deployment_info():
    """Show deployment information"""
    print("\n🎉 Production Deployment Complete!")
    print("=" * 40)
    print("\n📋 Service Information:")
    print("   API Endpoint: http://localhost:8000")
    print("   HTTPS Endpoint: https://localhost")
    print("   API Documentation: https://localhost/docs")
    print("   Health Check: https://localhost/health")
    
    print("\n🔧 Management Commands:")
    print("   View logs: docker-compose -f docker-compose.prod.yml logs -f")
    print("   Stop services: docker-compose -f docker-compose.prod.yml down")
    print("   Restart services: docker-compose -f docker-compose.prod.yml restart")
    print("   Update services: docker-compose -f docker-compose.prod.yml up -d --build")
    
    print("\n📊 Monitoring:")
    print("   Application logs: tail -f logs/app.log")
    print("   Error logs: tail -f logs/error.log")
    print("   Access logs: tail -f logs/access.log")
    print("   Security logs: tail -f logs/security.log")
    
    print("\n🔐 SSL Information:")
    print("   Current certificates: nginx/ssl/")
    print("   For production SSL: Run setup_ssl.py for guidance")
    
    print("\n⚠️  Important Notes:")
    print("   - Self-signed certificates are for development only")
    print("   - Replace with trusted certificates for production")
    print("   - Configure proper CORS origins for your frontend")
    print("   - Set up monitoring and alerting")
    print("   - Configure automated backups")

def main():
    """Main deployment function"""
    print("🚀 Production Deployment for Kerala Police FIR API")
    print("=" * 55)
    
    # Pre-deployment checks
    print("\n🔍 Running pre-deployment checks...")
    
    if not check_docker():
        print("❌ Docker or Docker Compose not installed.")
        print("Please install Docker and Docker Compose first.")
        sys.exit(1)
    
    if not check_environment():
        print("❌ Environment validation failed.")
        sys.exit(1)
    
    if not check_firebase_credentials():
        print("❌ Firebase credentials validation failed.")
        sys.exit(1)
    
    if not check_ssl_certificates():
        print("❌ SSL certificate setup failed.")
        sys.exit(1)
    
    print("✅ All pre-deployment checks passed!")
    
    # Deploy the application
    if not build_and_deploy():
        print("❌ Deployment failed.")
        sys.exit(1)
    
    # Wait for services to be ready
    if not wait_for_services():
        print("❌ Services failed to start properly.")
        print("Check the logs: docker-compose -f docker-compose.prod.yml logs")
        sys.exit(1)
    
    # Test HTTPS access
    check_ssl_access()
    
    # Show deployment information
    show_deployment_info()

if __name__ == "__main__":
    main() 