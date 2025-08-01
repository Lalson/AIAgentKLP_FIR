#!/usr/bin/env python3
"""
Debug Firebase Integration
Check why FIRs are not being stored
"""

import os
from dotenv import load_dotenv

def debug_firebase():
    """Debug Firebase initialization"""
    print("🔍 Debugging Firebase integration...")
    
    # Load environment variables
    load_dotenv()
    
    # Check environment variables
    print(f"FIREBASE_SERVICE_ACCOUNT_PATH: {os.getenv('FIREBASE_SERVICE_ACCOUNT_PATH')}")
    print(f"FIREBASE_PROJECT_ID: {os.getenv('FIREBASE_PROJECT_ID')}")
    print(f"FIREBASE_API_KEY: {os.getenv('FIREBASE_API_KEY')[:10] if os.getenv('FIREBASE_API_KEY') else 'None'}...")
    
    try:
        from firebase_config import initialize_firebase, FirestoreDB
        from firebase_admin import auth
        
        # Initialize Firebase
        print("\n🔥 Initializing Firebase...")
        initialize_firebase()
        print("✅ Firebase initialized")
        
        # Test Firestore
        print("\n🗄️  Testing Firestore...")
        db = FirestoreDB()
        print(f"Firestore available: {db.available}")
        
        if db.available:
            # Test FIR storage
            print("\n📝 Testing FIR storage...")
            fir_data = {
                'originalText': 'Debug test FIR',
                'translatedText': 'Debug test FIR',
                'predictedCrimeType': 'theft',
                'confidence': 0.8,
                'entities': {
                    'location': 'Test Location',
                    'date': '2025-08-01',
                    'person': ['Test Person']
                },
                'originalLanguage': 'english',
                'userId': 'debug_user',
                'timestamp': '2025-08-01T04:00:00Z'
            }
            
            fir_id = db.store_fir(fir_data)
            print(f"✅ FIR stored with ID: {fir_id}")
            
            # Test retrieval
            stored_fir = db.get_fir_by_id(fir_id)
            if stored_fir:
                print("✅ FIR retrieved successfully")
                print(f"   Crime type: {stored_fir.get('predictedCrimeType')}")
            else:
                print("❌ Failed to retrieve FIR")
        
        # Test Authentication
        print("\n🔐 Testing Authentication...")
        users = auth.list_users()
        print(f"Found {len(users.users)} users")
        
        for user in users.users:
            print(f"   User: {user.email} (UID: {user.uid})")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()

def test_classify_endpoint():
    """Test the classify endpoint"""
    print("\n🧪 Testing classify endpoint...")
    
    import requests
    
    # Test without authentication
    response = requests.post(
        "http://localhost:8000/classify_fir",
        json={"text": "Test FIR text for debugging"}
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"FIR ID: {data.get('firId')}")
        print(f"Crime type: {data.get('predictedCrimeType')}")
    else:
        print(f"Error: {response.text}")

def main():
    """Main debug function"""
    print("🚀 Firebase Debug Tool")
    print("="*40)
    
    debug_firebase()
    test_classify_endpoint()

if __name__ == "__main__":
    main() 