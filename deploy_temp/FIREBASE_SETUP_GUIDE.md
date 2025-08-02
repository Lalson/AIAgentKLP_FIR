# 🔥 Firebase Setup Guide for Production Features

This guide will help you set up Firebase for the Kerala Police FIR Classification API with authentication, Firestore database, and analytics.

## 📋 Prerequisites

1. **Google Cloud Project** - You'll need a Google Cloud project
2. **Firebase CLI** - Install Firebase CLI for local development
3. **Python Environment** - Ensure you have the required Python packages

## 🚀 Step 1: Create Firebase Project

### 1.1 Go to Firebase Console
- Visit [Firebase Console](https://console.firebase.google.com/)
- Click "Create a project" or select an existing project

### 1.2 Project Setup
- **Project name**: `kerala-police-fir-api` (or your preferred name)
- **Enable Google Analytics**: Optional (recommended for production)
- **Analytics location**: Select your region
- Click "Create project"

## 🔐 Step 2: Enable Authentication

### 2.1 Enable Firebase Auth
- In Firebase Console, go to **Authentication** → **Get started**
- Click **Sign-in method** tab
- Enable the authentication methods you need:
  - **Email/Password** (recommended for API access)
  - **Google** (optional)
  - **Phone** (optional)

### 2.2 Create Test Users (Optional)
- Go to **Authentication** → **Users**
- Click **Add user**
- Create test users for development:
  ```
  Email: test@keralapolice.gov.in
  Password: TestPassword123!
  ```

## 🗄️ Step 3: Set Up Firestore Database

### 3.1 Create Firestore Database
- Go to **Firestore Database** → **Create database**
- Choose **Start in test mode** (for development)
- Select **Location**: Choose the closest region to your users
- Click **Done**

### 3.2 Set Up Security Rules
- Go to **Firestore Database** → **Rules**
- Replace the default rules with:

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

## 🔑 Step 4: Generate Service Account Key

### 4.1 Create Service Account
- Go to **Project Settings** (gear icon) → **Service accounts**
- Click **Generate new private key**
- Choose **Firebase Admin SDK**
- Click **Generate key**
- Download the JSON file

### 4.2 Secure the Service Account Key
- **Rename** the downloaded file to `firebase-service-account.json`
- **Move** it to your project root directory
- **Add** it to `.gitignore` to prevent committing to version control

## ⚙️ Step 5: Environment Configuration

### 5.1 Set Environment Variables
Create a `.env` file in your project root:

```bash
# Firebase Configuration
FIREBASE_SERVICE_ACCOUNT_PATH=firebase-service-account.json

# Optional: Set Firebase project ID
FIREBASE_PROJECT_ID=your-project-id

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
```

### 5.2 Alternative: Environment Variable Method
Instead of using a file, you can set the service account as an environment variable:

```bash
export FIREBASE_SERVICE_ACCOUNT='{"type": "service_account", "project_id": "your-project-id", ...}'
```

## 🧪 Step 6: Test Firebase Integration

### 6.1 Install Dependencies
```bash
pip install -r requirements.txt
```

### 6.2 Test Firebase Connection
```bash
python -c "
from firebase_config import initialize_firebase, FirestoreDB
initialize_firebase()
db = FirestoreDB()
print('✅ Firebase connection successful!')
"
```

### 6.3 Run the API
```bash
uvicorn main:app --reload
```

### 6.4 Test Authentication
```bash
# Test health endpoint
curl http://localhost:8000/health

# Test with authentication (you'll need a real Firebase ID token)
curl -H "Authorization: Bearer YOUR_FIREBASE_ID_TOKEN" \
     -H "Content-Type: application/json" \
     -X POST http://localhost:8000/classify_fir \
     -d '{"text": "Test FIR text"}'
```

## 🔧 Step 7: Production Deployment

### 7.1 Update Security Rules for Production
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // FIRs collection
    match /FIRs/{document} {
      allow read: if request.auth != null && 
                   (request.auth.token.email_verified == true || 
                    request.auth.token.admin == true);
      allow write: if request.auth != null && 
                   request.auth.token.email_verified == true;
      allow create: if request.auth != null && 
                   request.auth.token.email_verified == true;
    }
    
    // Feedbacks collection
    match /Feedbacks/{document} {
      allow read: if request.auth != null && 
                   (request.auth.token.email_verified == true || 
                    request.auth.token.admin == true);
      allow write: if request.auth != null && 
                   request.auth.token.email_verified == true;
      allow create: if request.auth != null && 
                   request.auth.token.email_verified == true;
    }
  }
}
```

### 7.2 Docker Deployment
Update your `Dockerfile` to include Firebase configuration:

```dockerfile
# Add Firebase service account
COPY firebase-service-account.json /app/
ENV FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json
```

### 7.3 Environment Variables for Production
```bash
# Production environment variables
FIREBASE_SERVICE_ACCOUNT_PATH=/app/firebase-service-account.json
FIREBASE_PROJECT_ID=your-production-project-id
API_HOST=0.0.0.0
API_PORT=8000
```

## 📊 Step 8: Analytics and Monitoring

### 8.1 Enable Firebase Analytics
- Go to **Analytics** → **Get started**
- Follow the setup wizard
- This will provide insights into API usage

### 8.2 Set Up Monitoring
- Go to **Performance** → **Get started**
- Monitor API response times and errors
- Set up alerts for critical issues

## 🔒 Step 9: Security Best Practices

### 9.1 Service Account Security
- ✅ Never commit service account keys to version control
- ✅ Use environment variables in production
- ✅ Rotate service account keys regularly
- ✅ Use least privilege principle

### 9.2 Authentication Security
- ✅ Enable email verification for production users
- ✅ Implement rate limiting
- ✅ Use HTTPS in production
- ✅ Monitor authentication attempts

### 9.3 Database Security
- ✅ Regularly review Firestore security rules
- ✅ Implement data validation
- ✅ Set up backup and recovery procedures
- ✅ Monitor database access patterns

## 🚨 Troubleshooting

### Common Issues

#### 1. Firebase Initialization Error
```
Error: Failed to initialize Firebase
```
**Solution**: Check service account file path and permissions

#### 2. Authentication Token Error
```
Error: Firebase token verification failed
```
**Solution**: Ensure you're using valid Firebase ID tokens

#### 3. Firestore Permission Error
```
Error: Permission denied
```
**Solution**: Check Firestore security rules and user permissions

#### 4. Service Account Not Found
```
Error: No Firebase service account found
```
**Solution**: Verify service account file exists and is readable

### Debug Commands

```bash
# Test Firebase connection
python -c "from firebase_config import initialize_firebase; initialize_firebase()"

# Test Firestore operations
python -c "
from firebase_config import FirestoreDB
db = FirestoreDB()
print('Firestore connection successful')
"

# Test authentication
python -c "
from firebase_config import FirebaseAuth
# Test with a valid token
"
```

## 📚 Additional Resources

- [Firebase Documentation](https://firebase.google.com/docs)
- [Firebase Admin SDK Python](https://firebase.google.com/docs/admin/setup)
- [Firestore Security Rules](https://firebase.google.com/docs/firestore/security/get-started)
- [Firebase Authentication](https://firebase.google.com/docs/auth)

## 🎯 Next Steps

1. **Set up monitoring and alerting**
2. **Implement rate limiting**
3. **Add data validation and sanitization**
4. **Set up automated backups**
5. **Create user management dashboard**
6. **Implement audit logging**

---

**🎉 Congratulations!** Your Firebase integration is now ready for production use with the Kerala Police FIR Classification API. 