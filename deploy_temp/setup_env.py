#!/usr/bin/env python3
"""
Environment Setup Script
Helps configure environment variables for Firebase
"""

import os
import sys

def create_env_file():
    """Create .env file with Firebase configuration"""
    print("🔧 Setting up environment variables...")
    
    # Check if .env already exists
    if os.path.exists('.env'):
        print("⚠️  .env file already exists")
        response = input("Do you want to overwrite it? (y/N): ").strip().lower()
        if response != 'y':
            print("❌ Setup cancelled")
            return False
    
    # Get Firebase API key
    print("\n🔑 Firebase API Key Setup")
    print("1. Go to Firebase Console: https://console.firebase.google.com/")
    print("2. Select your project: klp-fir")
    print("3. Click Project Settings (gear icon)")
    print("4. Copy the 'Web API Key' (starts with AIzaSy...)")
    
    api_key = input("\nEnter your Firebase API Key: ").strip()
    
    if not api_key or not api_key.startswith('AIzaSy'):
        print("❌ Invalid API key format. Should start with 'AIzaSy'")
        return False
    
    # Create .env content
    env_content = f"""# Firebase Configuration
FIREBASE_SERVICE_ACCOUNT_PATH=firebase-service-account.json
FIREBASE_PROJECT_ID=klp-fir
FIREBASE_API_KEY={api_key}

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
WORKERS=4

# Security
CORS_ORIGINS=http://localhost:3000,https://your-frontend-domain.com
RATE_LIMIT_PER_MINUTE=100

# Monitoring
LOG_LEVEL=INFO
ENABLE_METRICS=true

# Optional: Redis for caching
REDIS_URL=redis://localhost:6379
"""
    
    # Write .env file
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print("✅ .env file created successfully!")
        print(f"   API Key: {api_key[:10]}...{api_key[-4:]}")
        return True
        
    except Exception as e:
        print(f"❌ Error creating .env file: {str(e)}")
        return False

def verify_setup():
    """Verify the setup is complete"""
    print("\n🧪 Verifying setup...")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        return False
    
    # Check if API key is set
    with open('.env', 'r') as f:
        content = f.read()
        if 'YOUR_API_KEY_HERE' in content:
            print("❌ API key not configured in .env file")
            return False
    
    print("✅ Environment setup verified")
    return True

def main():
    """Main function"""
    print("🚀 Firebase Environment Setup")
    print("="*40)
    
    # Create .env file
    if not create_env_file():
        return
    
    # Verify setup
    if not verify_setup():
        return
    
    print("\n🎉 Environment setup complete!")
    print("\n📋 Next steps:")
    print("1. Create test user in Firebase Console")
    print("2. Run: python setup_firebase.py")
    print("3. Run: python get_firebase_token.py")
    print("4. Run: python test_with_firebase.py")

if __name__ == "__main__":
    main() 