#!/usr/bin/env python3
"""
SSL Certificate Setup Script for Kerala Police FIR API
This script helps set up SSL certificates for production deployment.
"""

import os
import subprocess
import sys
from pathlib import Path

def check_openssl():
    """Check if OpenSSL is installed"""
    try:
        subprocess.run(["openssl", "version"], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def generate_self_signed_cert():
    """Generate self-signed SSL certificate for development"""
    print("🔐 Generating self-signed SSL certificate...")
    
    # Create SSL directory
    ssl_dir = Path("nginx/ssl")
    ssl_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate private key
    print("📝 Generating private key...")
    subprocess.run([
        "openssl", "genrsa", "-out", str(ssl_dir / "key.pem"), "2048"
    ], check=True)
    
    # Generate certificate signing request
    print("📋 Generating certificate signing request...")
    subprocess.run([
        "openssl", "req", "-new", "-key", str(ssl_dir / "key.pem"),
        "-out", str(ssl_dir / "cert.csr"), "-subj",
        "/C=IN/ST=Kerala/L=Thiruvananthapuram/O=Kerala Police/OU=IT Department/CN=localhost"
    ], check=True)
    
    # Generate self-signed certificate
    print("🔒 Generating self-signed certificate...")
    subprocess.run([
        "openssl", "x509", "-req", "-days", "365",
        "-in", str(ssl_dir / "cert.csr"),
        "-signkey", str(ssl_dir / "key.pem"),
        "-out", str(ssl_dir / "cert.pem")
    ], check=True)
    
    # Clean up CSR file
    (ssl_dir / "cert.csr").unlink()
    
    print("✅ Self-signed SSL certificate generated successfully!")
    print(f"📁 Certificate files created in: {ssl_dir}")
    print("⚠️  Note: Self-signed certificates are for development only.")
    print("   For production, use certificates from a trusted CA.")

def setup_lets_encrypt():
    """Guide for setting up Let's Encrypt certificates"""
    print("\n🌐 Let's Encrypt SSL Certificate Setup")
    print("=====================================")
    print("For production deployment, you should use Let's Encrypt certificates.")
    print("\n📋 Steps to set up Let's Encrypt:")
    print("1. Install Certbot:")
    print("   sudo apt-get update")
    print("   sudo apt-get install certbot python3-certbot-nginx")
    print("\n2. Obtain certificate:")
    print("   sudo certbot --nginx -d your-domain.com")
    print("\n3. Auto-renewal setup:")
    print("   sudo crontab -e")
    print("   Add: 0 12 * * * /usr/bin/certbot renew --quiet")
    print("\n4. Update nginx configuration to use Let's Encrypt certificates:")
    print("   ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;")
    print("   ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;")

def setup_production_ssl():
    """Guide for production SSL setup"""
    print("\n🚀 Production SSL Certificate Setup")
    print("===================================")
    print("For production deployment, you have several options:")
    print("\n1. Let's Encrypt (Free):")
    print("   - Automated certificate management")
    print("   - 90-day certificates with auto-renewal")
    print("   - Perfect for most production deployments")
    print("\n2. Commercial CA (Paid):")
    print("   - Longer validity periods (1-2 years)")
    print("   - Higher trust levels")
    print("   - Better for enterprise environments")
    print("\n3. Cloud Provider SSL:")
    print("   - AWS Certificate Manager")
    print("   - Google Cloud SSL")
    print("   - Azure App Service Certificates")
    print("\n📝 Next steps:")
    print("1. Choose your SSL certificate provider")
    print("2. Follow the setup guide for your chosen provider")
    print("3. Update the nginx configuration with your certificate paths")
    print("4. Test the SSL configuration")
    print("5. Set up automatic renewal if applicable")

def main():
    """Main function"""
    print("🔐 SSL Certificate Setup for Kerala Police FIR API")
    print("=" * 50)
    
    if not check_openssl():
        print("❌ OpenSSL is not installed. Please install OpenSSL first.")
        print("   Ubuntu/Debian: sudo apt-get install openssl")
        print("   macOS: brew install openssl")
        print("   Windows: Download from https://www.openssl.org/")
        sys.exit(1)
    
    print("✅ OpenSSL is installed")
    
    # Check if certificates already exist
    ssl_dir = Path("nginx/ssl")
    cert_file = ssl_dir / "cert.pem"
    key_file = ssl_dir / "key.pem"
    
    if cert_file.exists() and key_file.exists():
        print("⚠️  SSL certificates already exist.")
        response = input("Do you want to regenerate them? (y/N): ")
        if response.lower() != 'y':
            print("Keeping existing certificates.")
            return
    
    # Generate self-signed certificate
    try:
        generate_self_signed_cert()
    except subprocess.CalledProcessError as e:
        print(f"❌ Error generating SSL certificate: {e}")
        sys.exit(1)
    
    # Show production setup guide
    setup_lets_encrypt()
    setup_production_ssl()
    
    print("\n🎉 SSL setup completed!")
    print("\n📋 Next steps:")
    print("1. Start the production stack: docker-compose -f docker-compose.prod.yml up -d")
    print("2. Access your API at: https://localhost")
    print("3. For production, replace self-signed certificates with trusted ones")

if __name__ == "__main__":
    main() 