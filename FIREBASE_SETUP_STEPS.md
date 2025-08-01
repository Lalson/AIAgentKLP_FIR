# 🔥 Firebase Setup Steps - Complete Guide

This guide will walk you through setting up Firebase for your Kerala Police FIR Classification API step by step.

## 📋 **Prerequisites**

- ✅ Google account
- ✅ Firebase project (or create one)
- ✅ Python environment with dependencies installed

## 🚀 **Step 1: Create Firebase Project**

### 1.1 Go to Firebase Console
1. Visit [Firebase Console](https://console.firebase.google.com/)
2. Click "Create a project" or "Add project"

### 1.2 Project Setup
- **Project name**: `kerala-police-fir-api` (or your preferred name)
- **Enable Google Analytics**: Optional (recommended for production)
- **Analytics location**: Select your region (e.g., Asia Pacific)
- Click "Create project"

## 🔐 **Step 2: Enable Authentication**

### 2.1 Enable Firebase Auth
1. In Firebase Console, go to **Authentication** → **Get started**
2. Click **Sign-in method** tab
3. Enable the authentication methods:
   - **Email/Password** (recommended for API access)
   - **Google** (optional)
   - **Phone** (optional)

### 2.2 Create Test Users
1. Go to **Authentication** → **Users**
2. Click **Add user**
3. Create test users for development:
   ```
   Email: test@keralapolice.gov.in
   Password: TestPassword123!
   ```

## 🗄️ **Step 3: Set Up Firestore Database**

### 3.1 Create Firestore Database
1. Go to **Firestore Database** → **Create database**
2. Choose **Start in test mode** (for development)
3. Select **Location**: Choose the closest region to your users
4. Click **Done**

### 3.2 Set Up Security Rules
1. Go to **Firestore Database** → **Rules**
2. Replace the default rules with:

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // FIRs collection
    match /FIRs/{document} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                   request.auth.uid == resource.data.userId;
      allow create: if request.auth != null;
    }
    
    // Feedbacks collection
    match /Feedbacks/{document} {
      allow read: if request.auth != null;
      allow write: if request.auth != null && 
                   request.auth.uid == resource.data.userId;
      allow create: if request.auth != null;
    }
  }
}
```

## 🔑 **Step 4: Generate Service Account Key**

### 4.1 Create Service Account
1. Go to **Project Settings** (gear icon) → **Service accounts**
2. Click **Generate new private key**
3. Choose **Firebase Admin SDK**
4. Click **Generate key**
5. Download the JSON file

### 4.2 Secure the Service Account Key
1. **Rename** the downloaded file to `firebase-service-account.json`
2. **Move** it to your project root directory
3. **Verify** it's in `.gitignore` (already configured)

## ⚙️ **Step 5: Configure Environment**

### 5.1 Copy Environment Template
```bash
cp env.example .env
```

### 5.2 Edit Environment Variables
Edit `.env` file:
```bash
# Firebase Configuration
FIREBASE_SERVICE_ACCOUNT_PATH=firebase-service-account.json
FIREBASE_PROJECT_ID=your-project-id-from-service-account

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
```

## 🧪 **Step 6: Test Firebase Setup**

### 6.1 Run Setup Script
```bash
python setup_firebase.py
```

This script will:
- ✅ Check Firebase credentials
- ✅ Test Firebase connection
- ✅ Create test user
- ✅ Generate test token

### 6.2 Expected Output
```
🚀 Firebase Setup and Testing Script
==================================================
🔍 Checking Firebase credentials...
✅ Found service account file: firebase-service-account.json
✅ Service account file is valid
   Project ID: your-project-id
   Client Email: firebase-adminsdk-xxxxx@your-project-id.iam.gserviceaccount.com

🧪 Testing Firebase connection...
✅ Firebase initialized successfully
✅ Firestore connection successful
✅ Test document created: xxxxx
✅ Test document read successfully
✅ Test document deleted successfully

👤 Creating test user...
✅ Test user created: xxxxx
   Email: test@keralapolice.gov.in
   Display Name: Test User

🎫 Generating test Firebase ID token...
✅ Custom token generated successfully
   Token: eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...

🎉 Firebase setup completed successfully!
```

## 🎫 **Step 7: Get Real Firebase ID Token**

### 7.1 Get Firebase API Key
1. Go to **Project Settings** → **General**
2. Scroll down to **Your apps** section
3. Copy the **Web API Key**

### 7.2 Generate ID Token
```bash
python get_firebase_token.py
```

Follow the prompts:
1. Enter your Firebase API key
2. Choose authentication method (1 for Email/Password)
3. Enter email: `test@keralapolice.gov.in`
4. Enter password: `TestPassword123!`

### 7.3 Expected Output
```
🎫 Firebase Token Generator
========================================
Enter your Firebase API key: AIzaSyCxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

Choose authentication method:
1. Email/Password
2. Custom Token
Enter your choice (1 or 2): 1
Enter email: test@keralapolice.gov.in
Enter password: TestPassword123!

🔐 Getting ID token for test@keralapolice.gov.in...
✅ ID token generated successfully!

🔑 ID Token: eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...

📝 Use this token to test your API:
curl -H 'Authorization: Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9...' \
     -H 'Content-Type: application/json' \
     -X POST http://localhost:8000/classify_fir \
     -d '{"text": "Test FIR text"}'

💾 Token saved to .firebase_token for convenience
```

## 🧪 **Step 8: Test Complete Integration**

### 8.1 Start the Server
```bash
uvicorn main:app --reload
```

### 8.2 Run Integration Tests
```bash
python test_with_firebase.py
```

### 8.3 Expected Test Results
```
🚀 Starting Firebase Integration Test Suite
================================================================================
✅ Loaded Firebase token from .firebase_token

================================================================================
🧪 FIREBASE INTEGRATION TEST SUITE
================================================================================

------------------------------------------------------------
📋 Health Check
------------------------------------------------------------
✅ Health check passed
ℹ️  Status: healthy
ℹ️  Firebase initialized: True
ℹ️  Models loaded: True

------------------------------------------------------------
📋 FIR Classification with Authentication
------------------------------------------------------------
✅ Malayalam FIR classified successfully
ℹ️  Crime type: other
ℹ️  Confidence: 0.107
ℹ️  Language: malayalam
ℹ️  FIR ID: xxxxx

------------------------------------------------------------
📋 Feedback Submission
------------------------------------------------------------
✅ Feedback submitted successfully
ℹ️  Feedback ID: xxxxx
ℹ️  Corrected crime type: snatching
ℹ️  User ID: xxxxx

------------------------------------------------------------
📋 FIR Search
------------------------------------------------------------
✅ Search without filters successful
ℹ️  Total FIRs: 1
ℹ️  Results returned: 1
ℹ️  Has more: False

------------------------------------------------------------
📋 FIR Search with Filters
------------------------------------------------------------
✅ Search with crime type filter successful
ℹ️  Total FIRs: 1
ℹ️  Results returned: 1

------------------------------------------------------------
📋 Analytics
------------------------------------------------------------
✅ Analytics retrieved successfully
ℹ️  Total FIRs: 1
ℹ️  Top crime types: 1
ℹ️  Top locations: 0
ℹ️  Language distribution: {'malayalam': 1}

------------------------------------------------------------
📋 Duplicate Feedback Prevention
------------------------------------------------------------
✅ Duplicate feedback correctly rejected

================================================================================
🧪 TEST SUMMARY
================================================================================
✅ Passed: 6/6
❌ Failed: 0/6
✅ PASS health_check
✅ PASS classify_with_auth
✅ PASS feedback_submission
✅ PASS search_basic
✅ PASS search_with_filters
✅ PASS analytics
✅ PASS duplicate_feedback_prevention

🎉 ALL TESTS PASSED! Firebase integration is working correctly.
```

## 🎯 **Step 9: Manual Testing**

### 9.1 Test FIR Classification with Auth
```bash
curl -H "Authorization: Bearer YOUR_FIREBASE_TOKEN" \
     -H "Content-Type: application/json" \
     -X POST http://localhost:8000/classify_fir \
     -d '{"text": "ഒരു ഇരുചക്രവാഹനത്തിൽ സഞ്ചരിച്ച രണ്ട് അജ്ഞാതൻ എറണാകുളം എംജി റോഡിൽ എന്റെ ബാഗ് കവർച്ച ചെയ്തു."}'
```

### 9.2 Test Feedback Submission
```bash
curl -H "Authorization: Bearer YOUR_FIREBASE_TOKEN" \
     -H "Content-Type: application/json" \
     -X POST http://localhost:8000/feedback \
     -d '{"firId": "FIR_ID_HERE", "correctedCrimeType": "snatching"}'
```

### 9.3 Test Search
```bash
curl -H "Authorization: Bearer YOUR_FIREBASE_TOKEN" \
     "http://localhost:8000/search?crime_type=other&limit=10"
```

### 9.4 Test Analytics
```bash
curl "http://localhost:8000/analytics"
```

## 🚨 **Troubleshooting**

### Common Issues

#### 1. "Firebase service account file not found"
**Solution**: Ensure `firebase-service-account.json` is in the project root

#### 2. "Invalid service account file"
**Solution**: Download a fresh service account key from Firebase Console

#### 3. "Firebase connection failed"
**Solution**: Check your internet connection and Firebase project settings

#### 4. "Authentication failed"
**Solution**: Ensure the test user exists and credentials are correct

#### 5. "Permission denied"
**Solution**: Check Firestore security rules and ensure they're deployed

## 📚 **Next Steps**

### Production Deployment
1. **Update security rules** for production
2. **Set up monitoring** and alerting
3. **Configure SSL certificates**
4. **Set up automated backups**

### Advanced Features
1. **Real-time notifications**
2. **Advanced analytics dashboard**
3. **Machine learning model retraining**
4. **Multi-language support expansion**

---

**🎉 Congratulations!** Your Firebase integration is now complete and ready for production use. 