"""
Firebase configuration and utilities for authentication and Firestore
"""

import firebase_admin
from firebase_admin import credentials, firestore, auth
from firebase_admin.exceptions import FirebaseError
import os
import logging
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import json

logger = logging.getLogger(__name__)

# Initialize Firebase Admin SDK
def initialize_firebase():
    """Initialize Firebase Admin SDK"""
    try:
        # Check if Firebase is already initialized
        if not firebase_admin._apps:
            # Try to load service account key from environment variable
            service_account_info = os.getenv('FIREBASE_SERVICE_ACCOUNT')
            
            if service_account_info:
                # Parse JSON from environment variable
                cred_dict = json.loads(service_account_info)
                cred = credentials.Certificate(cred_dict)
            else:
                # Try to load from file
                service_account_path = os.getenv('FIREBASE_SERVICE_ACCOUNT_PATH', 'firebase-service-account.json')
                if os.path.exists(service_account_path):
                    cred = credentials.Certificate(service_account_path)
                else:
                    # Use default credentials (for local development)
                    logger.warning("No Firebase service account found. Using default credentials.")
                    cred = credentials.ApplicationDefault()
            
            firebase_admin.initialize_app(cred)
            logger.info("Firebase Admin SDK initialized successfully")
        else:
            logger.info("Firebase Admin SDK already initialized")
            
    except Exception as e:
        logger.error(f"Failed to initialize Firebase: {str(e)}")
        raise

# Get Firestore client
def get_firestore_client():
    """Get Firestore client"""
    try:
        return firestore.client()
    except Exception as e:
        logger.error(f"Failed to get Firestore client: {str(e)}")
        raise

# Firebase Authentication utilities
class FirebaseAuth:
    """Firebase Authentication utilities"""
    
    @staticmethod
    def verify_token(token: str) -> Optional[Dict[str, Any]]:
        """
        Verify Firebase ID token and return user info
        
        Args:
            token: Firebase ID token
            
        Returns:
            User info dict or None if invalid
        """
        try:
            # Remove 'Bearer ' prefix if present
            if token.startswith('Bearer '):
                token = token[7:]
            
            # Verify the token
            decoded_token = auth.verify_id_token(token)
            
            # Extract user info
            user_info = {
                'uid': decoded_token['uid'],
                'email': decoded_token.get('email'),
                'name': decoded_token.get('name'),
                'email_verified': decoded_token.get('email_verified', False)
            }
            
            logger.info(f"Token verified for user: {user_info['uid']}")
            return user_info
            
        except FirebaseError as e:
            logger.error(f"Firebase token verification failed: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Token verification error: {str(e)}")
            return None

# Firestore utilities
class FirestoreDB:
    """Firestore database utilities"""
    
    def __init__(self):
        try:
            self.db = get_firestore_client()
            self.available = True
        except Exception as e:
            logger.warning(f"Firestore not available: {str(e)}")
            self.db = None
            self.available = False
    
    def store_fir(self, fir_data: Dict[str, Any]) -> str:
        """
        Store FIR data in Firestore
        
        Args:
            fir_data: FIR data dictionary
            
        Returns:
            Document ID of the stored FIR
        """
        try:
            # Add timestamp if not present
            if 'timestamp' not in fir_data:
                fir_data['timestamp'] = firestore.SERVER_TIMESTAMP
            
            # Store in FIRs collection
            doc_ref = self.db.collection('FIRs').add(fir_data)
            fir_id = doc_ref[1].id
            
            logger.info(f"FIR stored successfully with ID: {fir_id}")
            return fir_id
            
        except Exception as e:
            logger.error(f"Failed to store FIR: {str(e)}")
            raise
    
    def store_feedback(self, feedback_data: Dict[str, Any]) -> str:
        """
        Store feedback data in Firestore
        
        Args:
            feedback_data: Feedback data dictionary
            
        Returns:
            Document ID of the stored feedback
        """
        try:
            # Add timestamp if not present
            if 'timestamp' not in feedback_data:
                feedback_data['timestamp'] = firestore.SERVER_TIMESTAMP
            
            # Check for duplicate feedback
            existing_feedback = self.db.collection('Feedbacks').where(
                'firId', '==', feedback_data['firId']
            ).where(
                'userId', '==', feedback_data['userId']
            ).limit(1).get()
            
            if existing_feedback:
                logger.warning(f"Duplicate feedback found for FIR {feedback_data['firId']} by user {feedback_data['userId']}")
                raise ValueError("Duplicate feedback not allowed")
            
            # Store in Feedbacks collection
            doc_ref = self.db.collection('Feedbacks').add(feedback_data)
            feedback_id = doc_ref[1].id
            
            logger.info(f"Feedback stored successfully with ID: {feedback_id}")
            return feedback_id
            
        except Exception as e:
            logger.error(f"Failed to store feedback: {str(e)}")
            raise
    
    def search_firs(self, 
                   crime_type: Optional[str] = None,
                   start_date: Optional[datetime] = None,
                   end_date: Optional[datetime] = None,
                   location: Optional[str] = None,
                   original_language: Optional[str] = None,
                   user_id: Optional[str] = None,
                   limit: int = 50,
                   offset: int = 0) -> Dict[str, Any]:
        """
        Search FIRs with filters
        
        Args:
            crime_type: Filter by crime type
            start_date: Start date for date range filter
            end_date: End date for date range filter
            location: Filter by location
            original_language: Filter by original language
            user_id: Filter by user ID
            limit: Number of results to return
            offset: Number of results to skip
            
        Returns:
            Dictionary with FIRs and pagination info
        """
        try:
            # Start with FIRs collection
            query = self.db.collection('FIRs')
            
            # Apply filters (simplified to avoid index requirements)
            # Note: For production, create composite indexes for better performance
            
            # Get all documents first (we'll filter in Python)
            docs = query.stream()
            
            # Convert to list and filter in Python
            firs = []
            for doc in docs:
                fir_data = doc.to_dict()
                fir_data['id'] = doc.id
                fir_data['firId'] = doc.id  # Add firId field
                
                # Apply filters in Python
                if crime_type and fir_data.get('predictedCrimeType') != crime_type:
                    continue
                if original_language and fir_data.get('originalLanguage') != original_language:
                    continue
                if user_id and fir_data.get('userId') != user_id:
                    continue
                if location and fir_data.get('entities', {}).get('location') != location:
                    continue
                
                # Ensure all required fields are present
                if 'processingTime' not in fir_data:
                    fir_data['processingTime'] = 0.0
                if 'modelInfo' not in fir_data:
                    fir_data['modelInfo'] = {
                        'classification_model': 'bert-base-multilingual-cased',
                        'translation_model': 'Helsinki-NLP/opus-mt-ml-en',
                        'ner_model': 'spaCy en_core_web_sm'
                    }
                
                firs.append(fir_data)
            
            # Sort by timestamp (newest first)
            firs.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
            
            # Apply pagination
            total_firs = len(firs)
            firs = firs[offset:offset + limit]
            
            # Apply date range filter in Python (Firestore doesn't support range queries on multiple fields)
            if start_date or end_date:
                filtered_firs = []
                for fir in firs:
                    fir_timestamp = fir.get('timestamp')
                    if fir_timestamp:
                        if isinstance(fir_timestamp, datetime):
                            fir_date = fir_timestamp
                        else:
                            # Convert Firestore timestamp to datetime
                            fir_date = fir_timestamp
                        
                        if start_date and fir_date < start_date:
                            continue
                        if end_date and fir_date > end_date:
                            continue
                        filtered_firs.append(fir)
                firs = filtered_firs
                total_firs = len(firs)
            
            return {
                'firs': firs,
                'total': total_firs,
                'limit': limit,
                'offset': offset,
                'has_more': len(firs) == limit
            }
            
        except Exception as e:
            logger.error(f"Failed to search FIRs: {str(e)}")
            raise
    
    def get_fir_by_id(self, fir_id: str) -> Optional[Dict[str, Any]]:
        """
        Get FIR by ID
        
        Args:
            fir_id: FIR document ID
            
        Returns:
            FIR data or None if not found
        """
        try:
            doc = self.db.collection('FIRs').document(fir_id).get()
            if doc.exists:
                fir_data = doc.to_dict()
                fir_data['id'] = doc.id
                return fir_data
            else:
                return None
                
        except Exception as e:
            logger.error(f"Failed to get FIR by ID: {str(e)}")
            raise
    
    def get_analytics(self) -> Dict[str, Any]:
        """
        Get analytics data
        
        Returns:
            Analytics data dictionary
        """
        try:
            # Get all FIRs for analytics
            docs = self.db.collection('FIRs').stream()
            
            crime_types = {}
            locations = {}
            languages = {}
            total_firs = 0
            
            for doc in docs:
                fir_data = doc.to_dict()
                total_firs += 1
                
                # Count crime types
                crime_type = fir_data.get('predictedCrimeType', 'unknown')
                crime_types[crime_type] = crime_types.get(crime_type, 0) + 1
                
                # Count languages
                language = fir_data.get('originalLanguage', 'unknown')
                languages[language] = languages.get(language, 0) + 1
                
                # Count locations
                entities = fir_data.get('entities', {})
                location = entities.get('location')
                if location:
                    locations[location] = locations.get(location, 0) + 1
            
            # Get top 5 crime types
            top_crime_types = sorted(crime_types.items(), key=lambda x: x[1], reverse=True)[:5]
            
            # Get top 5 locations
            top_locations = sorted(locations.items(), key=lambda x: x[1], reverse=True)[:5]
            
            return {
                'total_firs': total_firs,
                'top_crime_types': top_crime_types,
                'top_locations': top_locations,
                'language_distribution': languages,
                'crime_type_distribution': crime_types
            }
            
        except Exception as e:
            logger.error(f"Failed to get analytics: {str(e)}")
            raise

# Initialize Firebase on module import (only if credentials are available)
try:
    initialize_firebase()
except Exception as e:
    logger.warning(f"Firebase initialization skipped: {str(e)}")
    logger.info("Firebase features will be disabled. Set up Firebase credentials to enable full functionality.") 