#!/usr/bin/env python3
"""
Quick Firebase Setup
Simple script to set up Firebase environment
"""

import os

def create_env_file():
    """Create .env file with Firebase configuration"""
    print("🔧 Creating .env file...")
    
    # Get API key from user
    print("\n🔑 Please get your Firebase API Key:")
    print("1. Go to: https://console.firebase.google.com/")
    print("2. Select project: klp-fir")
    print("3. Click Project Settings (gear icon)")
    print("4. Copy 'Web API Key' (starts with AIzaSy...)")
    
    api_key = input("\nPaste your Firebase API Key: ").strip()
    
    if not api_key or not api_key.startswith('AIzaSy'):
        print("❌ Invalid API key. Should start with 'AIzaSy'")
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
"""
    
    # Write .env file
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print("✅ .env file created successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def create_test_user():
    """Create test user in Firebase"""
    print("\n👤 Creating test user...")
    
    try:
        from firebase_admin import auth
        
        # Check if user already exists
        try:
            user = auth.get_user_by_email("test@keralapolice.gov.in")
            print("✅ Test user already exists")
            return True
        except:
            pass
        
        # Create user
        user = auth.create_user(
            email="test@keralapolice.gov.in",
            password="TestPassword123!",
            display_name="Test User"
        )
        
        print(f"✅ Test user created: {user.uid}")
        return True
        
    except Exception as e:
        print(f"❌ Error creating user: {str(e)}")
        print("Please create user manually in Firebase Console:")
        print("Authentication → Users → Add user")
        print("Email: test@keralapolice.gov.in")
        print("Password: TestPassword123!")
        return False

def main():
    """Main function"""
    print("🚀 Quick Firebase Setup")
    print("="*30)
    
    # Create .env file
    if not create_env_file():
        return
    
    # Create test user
    create_test_user()
    
    print("\n🎉 Setup complete!")
    print("\n📋 Next steps:")
    print("1. Run: python setup_firebase.py")
    print("2. Run: python get_firebase_token.py")
    print("3. Run: python test_with_firebase.py")

if __name__ == "__main__":
    main() 