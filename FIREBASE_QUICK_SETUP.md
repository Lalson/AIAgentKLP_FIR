# 🔥 Firebase Quick Setup Guide

## 🚀 **Step 1: Create Firebase Project**

### 1.1 Go to Firebase Console
- **URL**: https://console.firebase.google.com/
- **Action**: Click "Create a project" or "Add project"

### 1.2 Project Details
- **Project name**: `klp-fir` (or `kerala-police-fir-api`)
- **Google Analytics**: Enable (recommended)
- **Location**: Asia Pacific (asia-southeast1)
- **Click**: "Create project"

## 🔐 **Step 2: Enable Authentication**

### 2.1 Access Authentication
- **In Firebase Console**: Click "Authentication" in left sidebar
- **Click**: "Get started"

### 2.2 Enable Email/Password
- **Tab**: "Sign-in method"
- **Find**: "Email/Password"
- **Click**: Edit (pencil icon)
- **Toggle**: "Enable" ON
- **Click**: "Save"

### 2.3 Create Test User
- **Tab**: "Users"
- **Click**: "Add user"
- **Email**: `test@keralapolice.gov.in`
- **Password**: `TestPassword123!`
- **Click**: "Add user"

## 🗄️ **Step 3: Create Firestore Database**

### 3.1 Access Firestore
- **In Firebase Console**: Click "Firestore Database" in left sidebar
- **Click**: "Create database"

### 3.2 Security Rules
- **Select**: "Start in test mode"
- **Click**: "Next"

### 3.3 Location
- **Select**: `asia-southeast1 (Singapore)` or `asia-south1 (Mumbai)`
- **Click**: "Done"

### 3.4 Set Security Rules
- **Tab**: "Rules"
- **Replace** existing rules with:

```javascript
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
```

- **Click**: "Publish"

## 🔑 **Step 4: Get API Key**

### 4.1 Project Settings
- **Click**: Gear icon (⚙️) next to "Project Overview"
- **Click**: "Project settings"

### 4.2 Copy API Key
- **Tab**: "General"
- **Scroll down**: "Your apps" section
- **Copy**: "Web API Key" (starts with `AIzaSy...`)

## ✅ **Step 5: Verify Setup**

After completing the above steps, run these commands:

```bash
# Test Firebase connection
python setup_firebase.py

# Get Firebase token
python get_firebase_token.py

# Test complete integration
python test_with_firebase.py
```

## 🎯 **Expected Results**

✅ **Firebase project created**: `klp-fir`  
✅ **Authentication enabled**: Email/Password  
✅ **Test user created**: `test@keralapolice.gov.in`  
✅ **Firestore database**: Created and configured  
✅ **Security rules**: Published  
✅ **API key**: Available for token generation  

---

**⏱️ Estimated time**: 10-15 minutes  
**📱 Required**: Web browser with Google account access 