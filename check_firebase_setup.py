#!/usr/bin/env python3
"""
Firebase Setup Progress Checker
Helps verify what's been completed and what still needs to be done
"""

import os
import json
import requests
from datetime import datetime

def check_service_account():
    """Check if service account file exists and is valid"""
    print("🔍 Checking Firebase service account...")
    
    if not os.path.exists('firebase-service-account.json'):
        print("❌ firebase-service-account.json not found")
        return False, None
    
    try:
        with open('firebase-service-account.json', 'r') as f:
            creds = json.load(f)
        
        required_fields = ['type', 'project_id', 'private_key_id', 'private_key', 'client_email']
        missing_fields = [field for field in required_fields if field not in creds]
        
        if missing_fields:
            print(f"❌ Invalid service account file. Missing: {missing_fields}")
            return False, None
        
        print(f"✅ Service account file is valid")
        print(f"   Project ID: {creds.get('project_id')}")
        print(f"   Client Email: {creds.get('client_email')}")
        
        return True, creds.get('project_id')
        
    except Exception as e:
        print(f"❌ Error reading service account: {str(e)}")
        return False, None

def check_firestore_api(project_id):
    """Check if Firestore API is enabled"""
    print(f"\n🗄️  Checking Firestore API for project: {project_id}")
    
    try:
        from firebase_config import initialize_firebase, FirestoreDB
        
        # Try to initialize Firebase
        initialize_firebase()
        
        # Try to connect to Firestore
        db = FirestoreDB()
        
        if db.available:
            print("✅ Firestore API is enabled and working")
            return True
        else:
            print("❌ Firestore API is not enabled or not accessible")
            print("   Please enable Firestore in Firebase Console")
            return False
            
    except Exception as e:
        error_msg = str(e)
        if "SERVICE_DISABLED" in error_msg or "firestore.googleapis.com" in error_msg:
            print("❌ Firestore API is not enabled")
            print("   Please enable Firestore in Firebase Console:")
            print(f"   https://console.firebase.google.com/project/{project_id}/firestore")
            return False
        else:
            print(f"❌ Error checking Firestore: {error_msg}")
            return False

def check_authentication(project_id):
    """Check if Authentication is set up"""
    print(f"\n🔐 Checking Authentication for project: {project_id}")
    
    try:
        from firebase_admin import auth
        
        # Try to list users (this will fail if auth is not enabled)
        users = auth.list_users()
        print("✅ Authentication is enabled")
        
        # Check if test user exists
        test_user = None
        for user in users.users:
            if user.email == "test@keralapolice.gov.in":
                test_user = user
                break
        
        if test_user:
            print("✅ Test user exists: test@keralapolice.gov.in")
            return True, True
        else:
            print("⚠️  Test user not found. Please create test user in Firebase Console")
            return True, False
            
    except Exception as e:
        error_msg = str(e)
        if "AUTH_DISABLED" in error_msg or "authentication" in error_msg.lower():
            print("❌ Authentication is not enabled")
            print("   Please enable Authentication in Firebase Console:")
            print(f"   https://console.firebase.google.com/project/{project_id}/authentication")
            return False, False
        else:
            print(f"❌ Error checking Authentication: {error_msg}")
            return False, False

def check_api_key():
    """Check if API key is available"""
    print(f"\n🔑 Checking Firebase API Key...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        with open('.env', 'r') as f:
            content = f.read()
            if 'FIREBASE_API_KEY' in content:
                print("✅ API key found in .env file")
                return True
    
    print("⚠️  API key not found in .env file")
    print("   You'll need to get the API key from Firebase Console:")
    print("   Project Settings → General → Web API Key")
    return False

def print_setup_instructions():
    """Print setup instructions based on what's missing"""
    print("\n" + "="*80)
    print("📋 FIREBASE SETUP INSTRUCTIONS")
    print("="*80)
    
    print("\n🚀 **Step 1: Firebase Console Setup**")
    print("1. Go to: https://console.firebase.google.com/")
    print("2. Select your project: klp-fir")
    print("3. Enable Authentication:")
    print("   - Click 'Authentication' → 'Get started'")
    print("   - Enable 'Email/Password'")
    print("   - Create user: test@keralapolice.gov.in / TestPassword123!")
    print("4. Create Firestore Database:")
    print("   - Click 'Firestore Database' → 'Create database'")
    print("   - Choose 'Start in test mode'")
    print("   - Select location: asia-southeast1")
    print("   - Set security rules (see FIREBASE_QUICK_SETUP.md)")
    
    print("\n🔑 **Step 2: Get API Key**")
    print("1. Go to Project Settings (gear icon)")
    print("2. Copy 'Web API Key' (starts with AIzaSy...)")
    print("3. Add to .env file: FIREBASE_API_KEY=your_api_key")
    
    print("\n🧪 **Step 3: Test Setup**")
    print("After completing the above steps, run:")
    print("python setup_firebase.py")
    print("python get_firebase_token.py")
    print("python test_with_firebase.py")

def main():
    """Main function to check Firebase setup progress"""
    print("🚀 Firebase Setup Progress Checker")
    print("="*50)
    
    # Check service account
    sa_valid, project_id = check_service_account()
    
    if not sa_valid:
        print("\n❌ Service account setup incomplete")
        print_setup_instructions()
        return
    
    # Check Firestore
    firestore_ok = check_firestore_api(project_id)
    
    # Check Authentication
    auth_ok, test_user_ok = check_authentication(project_id)
    
    # Check API key
    api_key_ok = check_api_key()
    
    # Summary
    print("\n" + "="*50)
    print("📊 SETUP PROGRESS SUMMARY")
    print("="*50)
    
    print(f"✅ Service Account: {'✅' if sa_valid else '❌'}")
    print(f"🗄️  Firestore API: {'✅' if firestore_ok else '❌'}")
    print(f"🔐 Authentication: {'✅' if auth_ok else '❌'}")
    print(f"👤 Test User: {'✅' if test_user_ok else '❌'}")
    print(f"🔑 API Key: {'✅' if api_key_ok else '❌'}")
    
    # Overall status
    all_ok = sa_valid and firestore_ok and auth_ok and test_user_ok and api_key_ok
    
    if all_ok:
        print("\n🎉 ALL SETUP COMPLETE!")
        print("You can now run the test scripts:")
        print("python setup_firebase.py")
        print("python get_firebase_token.py")
        print("python test_with_firebase.py")
    else:
        print("\n⚠️  SETUP INCOMPLETE")
        print_setup_instructions()

if __name__ == "__main__":
    main() 