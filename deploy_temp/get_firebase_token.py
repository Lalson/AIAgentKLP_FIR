#!/usr/bin/env python3
"""
Firebase Token Generator
Helps get real Firebase ID tokens for testing the API
"""

import requests
import json
import sys

def get_id_token_from_custom_token(custom_token, api_key):
    """Convert custom token to ID token using Firebase Auth REST API"""
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key={api_key}"
    
    data = {
        "token": custom_token,
        "returnSecureToken": True
    }
    
    try:
        response = requests.post(url, json=data)
        response.raise_for_status()
        
        result = response.json()
        if 'idToken' in result:
            return result['idToken']
        else:
            print(f"❌ Error: {result.get('error', {}).get('message', 'Unknown error')}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {str(e)}")
        return None

def get_id_token_from_email_password(email, password, api_key):
    """Get ID token using email/password authentication"""
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={api_key}"
    
    data = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }
    
    try:
        response = requests.post(url, json=data)
        response.raise_for_status()
        
        result = response.json()
        if 'idToken' in result:
            return result['idToken']
        else:
            print(f"❌ Error: {result.get('error', {}).get('message', 'Unknown error')}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {str(e)}")
        return None

def main():
    """Main function"""
    print("🎫 Firebase Token Generator")
    print("=" * 40)
    
    # Get Firebase API key
    api_key = input("Enter your Firebase API key (from Project Settings > General): ").strip()
    if not api_key:
        print("❌ API key is required")
        sys.exit(1)
    
    print("\nChoose authentication method:")
    print("1. Email/Password")
    print("2. Custom Token")
    
    choice = input("Enter your choice (1 or 2): ").strip()
    
    if choice == "1":
        # Email/Password authentication
        email = input("Enter email: ").strip()
        password = input("Enter password: ").strip()
        
        if not email or not password:
            print("❌ Email and password are required")
            sys.exit(1)
        
        print(f"\n🔐 Getting ID token for {email}...")
        id_token = get_id_token_from_email_password(email, password, api_key)
        
    elif choice == "2":
        # Custom token authentication
        custom_token = input("Enter custom token: ").strip()
        
        if not custom_token:
            print("❌ Custom token is required")
            sys.exit(1)
        
        print("\n🔄 Converting custom token to ID token...")
        id_token = get_id_token_from_custom_token(custom_token, api_key)
        
    else:
        print("❌ Invalid choice")
        sys.exit(1)
    
    if id_token:
        print("\n✅ ID token generated successfully!")
        print(f"\n🔑 ID Token: {id_token}")
        print("\n📝 Use this token to test your API:")
        print(f"curl -H 'Authorization: Bearer {id_token}' \\")
        print("     -H 'Content-Type: application/json' \\")
        print("     -X POST http://localhost:8000/classify_fir \\")
        print("     -d '{\"text\": \"Test FIR text\"}'")
        
        # Save token to file for convenience
        with open('.firebase_token', 'w') as f:
            f.write(id_token)
        print("\n💾 Token saved to .firebase_token for convenience")
        
    else:
        print("\n❌ Failed to generate ID token")
        sys.exit(1)

if __name__ == "__main__":
    main() 