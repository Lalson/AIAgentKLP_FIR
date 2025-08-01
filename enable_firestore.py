#!/usr/bin/env python3
"""
Firestore API Enabler
Helps enable Firestore API for the Firebase project
"""

import webbrowser
import time

def enable_firestore_api():
    """Guide user to enable Firestore API"""
    print("🗄️  Enabling Firestore API...")
    print("\nThe Firestore API needs to be enabled for your project.")
    print("I'll open the Google Cloud Console to enable it.")
    
    # URL to enable Firestore API
    enable_url = "https://console.developers.google.com/apis/api/firestore.googleapis.com/overview?project=klp-fir"
    
    print(f"\n🔗 Opening: {enable_url}")
    
    try:
        webbrowser.open(enable_url)
        print("✅ Browser opened to enable Firestore API")
    except:
        print("❌ Could not open browser automatically")
        print(f"Please manually visit: {enable_url}")
    
    print("\n📋 Steps to enable Firestore API:")
    print("1. Click 'Enable' button")
    print("2. Wait for the API to be enabled (usually takes 1-2 minutes)")
    print("3. Come back here and press Enter to continue")
    
    input("\nPress Enter when you've enabled the Firestore API...")
    
    return True

def create_firestore_database():
    """Guide user to create Firestore database"""
    print("\n🗄️  Creating Firestore Database...")
    
    # URL to create Firestore database
    firestore_url = "https://console.firebase.google.com/project/klp-fir/firestore"
    
    print(f"\n🔗 Opening: {firestore_url}")
    
    try:
        webbrowser.open(firestore_url)
        print("✅ Browser opened to create Firestore database")
    except:
        print("❌ Could not open browser automatically")
        print(f"Please manually visit: {firestore_url}")
    
    print("\n📋 Steps to create Firestore database:")
    print("1. Click 'Create database'")
    print("2. Choose 'Start in test mode'")
    print("3. Select location: 'asia-southeast1 (Singapore)'")
    print("4. Click 'Done'")
    print("5. Wait for database creation to complete")
    print("6. Come back here and press Enter to continue")
    
    input("\nPress Enter when you've created the Firestore database...")
    
    return True

def set_security_rules():
    """Guide user to set security rules"""
    print("\n🔒 Setting up Security Rules...")
    
    # URL to set security rules
    rules_url = "https://console.firebase.google.com/project/klp-fir/firestore/rules"
    
    print(f"\n🔗 Opening: {rules_url}")
    
    try:
        webbrowser.open(rules_url)
        print("✅ Browser opened to set security rules")
    except:
        print("❌ Could not open browser automatically")
        print(f"Please manually visit: {rules_url}")
    
    print("\n📋 Steps to set security rules:")
    print("1. Replace the existing rules with:")
    print("""
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /FIRs/{document} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                   request.auth.uid == resource.data.userId;
      allow create: if request.auth != null;
    }
    
    match /Feedbacks/{document} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                   request.auth.uid == resource.data.userId;
      allow create: if request.auth != null;
    }
  }
}
    """)
    print("2. Click 'Publish'")
    print("3. Come back here and press Enter to continue")
    
    input("\nPress Enter when you've published the security rules...")
    
    return True

def create_test_user():
    """Guide user to create test user"""
    print("\n👤 Creating Test User...")
    
    # URL to create test user
    auth_url = "https://console.firebase.google.com/project/klp-fir/authentication/users"
    
    print(f"\n🔗 Opening: {auth_url}")
    
    try:
        webbrowser.open(auth_url)
        print("✅ Browser opened to create test user")
    except:
        print("❌ Could not open browser automatically")
        print(f"Please manually visit: {auth_url}")
    
    print("\n📋 Steps to create test user:")
    print("1. Click 'Add user'")
    print("2. Enter Email: test@keralapolice.gov.in")
    print("3. Enter Password: TestPassword123!")
    print("4. Click 'Add user'")
    print("5. Come back here and press Enter to continue")
    
    input("\nPress Enter when you've created the test user...")
    
    return True

def test_setup():
    """Test the complete setup"""
    print("\n🧪 Testing Complete Setup...")
    
    try:
        from firebase_config import initialize_firebase, FirestoreDB
        from firebase_admin import auth
        
        # Initialize Firebase
        initialize_firebase()
        print("✅ Firebase initialized")
        
        # Test Firestore
        db = FirestoreDB()
        if db.available:
            print("✅ Firestore connection successful")
        else:
            print("❌ Firestore connection failed")
            return False
        
        # Test Authentication
        users = auth.list_users()
        test_user = None
        for user in users.users:
            if user.email == "test@keralapolice.gov.in":
                test_user = user
                break
        
        if test_user:
            print("✅ Test user found")
        else:
            print("❌ Test user not found")
            return False
        
        print("\n🎉 All tests passed! Firebase setup is complete.")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
        return False

def main():
    """Main function"""
    print("🚀 Firebase Complete Setup Guide")
    print("="*40)
    
    # Step 1: Enable Firestore API
    enable_firestore_api()
    
    # Step 2: Create Firestore database
    create_firestore_database()
    
    # Step 3: Set security rules
    set_security_rules()
    
    # Step 4: Create test user
    create_test_user()
    
    # Step 5: Test setup
    print("\n⏳ Waiting 30 seconds for changes to propagate...")
    time.sleep(30)
    
    if test_setup():
        print("\n🎉 FIREBASE SETUP COMPLETE!")
        print("\n📋 Next steps:")
        print("1. Run: python get_firebase_token.py")
        print("2. Run: python test_with_firebase.py")
    else:
        print("\n⚠️  Setup incomplete. Please check the steps above.")

if __name__ == "__main__":
    main() 