#!/usr/bin/env python3
"""
Firebase Setup and Testing Script
Helps configure Firebase and test the integration
"""

import os
import json
import sys
from pathlib import Path

def check_firebase_credentials():
    """Check if Firebase credentials are properly configured"""
    print("🔍 Checking Firebase credentials...")
    
    # Check for service account file
    service_account_paths = [
        "firebase-service-account.json",
        ".firebase/firebase-service-account.json",
        os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")
    ]
    
    service_account_file = None
    for path in service_account_paths:
        if path and os.path.exists(path):
            service_account_file = path
            break
    
    if not service_account_file:
        print("❌ Firebase service account file not found!")
        print("   Please download the service account JSON from Firebase Console")
        print("   and save it as 'firebase-service-account.json'")
        return False
    
    print(f"✅ Found service account file: {service_account_file}")
    
    # Validate JSON structure
    try:
        with open(service_account_file, 'r') as f:
            creds = json.load(f)
        
        required_fields = ['type', 'project_id', 'private_key_id', 'private_key', 'client_email']
        missing_fields = [field for field in required_fields if field not in creds]
        
        if missing_fields:
            print(f"❌ Invalid service account file. Missing fields: {missing_fields}")
            return False
        
        print(f"✅ Service account file is valid")
        print(f"   Project ID: {creds.get('project_id')}")
        print(f"   Client Email: {creds.get('client_email')}")
        
        # Set environment variable
        os.environ['FIREBASE_SERVICE_ACCOUNT_PATH'] = service_account_file
        os.environ['FIREBASE_PROJECT_ID'] = creds.get('project_id')
        
        return True
        
    except json.JSONDecodeError:
        print("❌ Invalid JSON in service account file")
        return False
    except Exception as e:
        print(f"❌ Error reading service account file: {str(e)}")
        return False

def test_firebase_connection():
    """Test Firebase connection"""
    print("\n🧪 Testing Firebase connection...")
    
    try:
        from firebase_config import initialize_firebase, FirestoreDB, FirebaseAuth
        from firebase_admin import firestore
        
        # Initialize Firebase
        initialize_firebase()
        print("✅ Firebase initialized successfully")
        
        # Test Firestore
        db = FirestoreDB()
        if db.available:
            print("✅ Firestore connection successful")
            
            # Test basic operations
            test_doc = {
                'test': True,
                'timestamp': firestore.SERVER_TIMESTAMP
            }
            
            # Add test document
            doc_ref = db.db.collection('test').add(test_doc)
            print(f"✅ Test document created: {doc_ref[1].id}")
            
            # Read test document
            doc = db.db.collection('test').document(doc_ref[1].id).get()
            if doc.exists:
                print("✅ Test document read successfully")
            
            # Delete test document
            db.db.collection('test').document(doc_ref[1].id).delete()
            print("✅ Test document deleted successfully")
            
        else:
            print("❌ Firestore connection failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Firebase connection test failed: {str(e)}")
        return False

def create_test_user():
    """Create a test user for authentication testing"""
    print("\n👤 Creating test user...")
    
    try:
        from firebase_admin import auth
        
        # Check if test user already exists
        try:
            user = auth.get_user_by_email("test@keralapolice.gov.in")
            print("✅ Test user already exists")
            return user.uid
        except:
            pass
        
        # Create test user
        user = auth.create_user(
            email="test@keralapolice.gov.in",
            password="TestPassword123!",
            display_name="Test User"
        )
        
        print(f"✅ Test user created: {user.uid}")
        print(f"   Email: {user.email}")
        print(f"   Display Name: {user.display_name}")
        
        return user.uid
        
    except Exception as e:
        print(f"❌ Failed to create test user: {str(e)}")
        return None

def generate_test_token():
    """Generate a test Firebase ID token"""
    print("\n🎫 Generating test Firebase ID token...")
    
    try:
        from firebase_admin import auth
        
        # Get test user
        user = auth.get_user_by_email("test@keralapolice.gov.in")
        
        # Create custom token
        custom_token = auth.create_custom_token(user.uid)
        
        print("✅ Custom token generated successfully")
        print(f"   Token: {custom_token.decode()}")
        print("\n📝 To get a real ID token, use the Firebase Auth REST API:")
        print("   curl -X POST 'https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken' \\")
        print("        -H 'Content-Type: application/json' \\")
        print("        -d '{\"token\": \"CUSTOM_TOKEN_HERE\", \"returnSecureToken\": true}'")
        
        return custom_token.decode()
        
    except Exception as e:
        print(f"❌ Failed to generate test token: {str(e)}")
        return None

def main():
    """Main setup function"""
    print("🚀 Firebase Setup and Testing Script")
    print("=" * 50)
    
    # Step 1: Check credentials
    if not check_firebase_credentials():
        print("\n❌ Firebase setup incomplete. Please check the credentials.")
        sys.exit(1)
    
    # Step 2: Test connection
    if not test_firebase_connection():
        print("\n❌ Firebase connection failed. Please check your configuration.")
        sys.exit(1)
    
    # Step 3: Create test user
    user_uid = create_test_user()
    if not user_uid:
        print("\n⚠️  Test user creation failed. You can create one manually in Firebase Console.")
    
    # Step 4: Generate test token
    token = generate_test_token()
    if not token:
        print("\n⚠️  Test token generation failed.")
    
    print("\n🎉 Firebase setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Test the API with real Firebase tokens")
    print("2. Run the production features test suite")
    print("3. Deploy to production")
    
    if token:
        print(f"\n🔑 Test custom token: {token}")
        print("   Use this token to test authentication endpoints")

if __name__ == "__main__":
    main() 