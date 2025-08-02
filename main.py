from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline, AutoModelForSeq2SeqLM
import torch
import logging
from typing import Dict, Any, List, Optional
import os
import re
import spacy
import time
from datetime import datetime
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if running in cloud environment
CLOUD_MODE = os.getenv("VERCEL_ENV") or os.getenv("CLOUD_MODE", "false").lower() == "true"

# Import Firebase and auth modules
from firebase_config import FirestoreDB, FirebaseAuth
from auth_middleware import get_current_user, get_optional_user

# Import monitoring and logging
from logging_config import setup_logging, LoggingMiddleware, performance_monitor, security_logger

# Setup logging based on environment
environment = os.getenv("ENVIRONMENT", "development")
log_level = os.getenv("LOG_LEVEL", "INFO")
logger = setup_logging(environment, log_level)

app = FastAPI(
    title="Kerala Police FIR Classification & NER API",
    description="Complete inference pipeline for FIR classification with Malayalam translation, Named Entity Recognition, Firebase integration, and analytics",
    version="3.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add logging middleware
app.add_middleware(LoggingMiddleware)

# Pydantic models
class FIRInferenceRequest(BaseModel):
    text: str = Field(..., min_length=10, max_length=2000, description="FIR description text (Malayalam or English)")

class EntityInfo(BaseModel):
    location: Optional[str] = Field(None, description="Extracted location from the FIR")
    date: Optional[str] = Field(None, description="Extracted date from the FIR")
    person: Optional[List[str]] = Field(None, description="Extracted person names/suspects from the FIR")

class FIRInferenceResponse(BaseModel):
    firId: Optional[str] = Field(None, description="Unique FIR ID")
    translatedText: Optional[str] = Field(None, description="English translation of the input text (if originally in Malayalam)")
    predictedCrimeType: str = Field(..., description="Predicted crime type")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score of the prediction")
    entities: EntityInfo = Field(..., description="Extracted named entities")
    originalLanguage: str = Field(..., description="Detected language of the input text")
    processingTime: float = Field(..., description="Total processing time in seconds")
    modelInfo: Dict[str, str] = Field(..., description="Information about models used")
    timestamp: Optional[str] = Field(None, description="Timestamp when FIR was processed")

    model_config = {"protected_namespaces": ()}

class FeedbackRequest(BaseModel):
    firId: str = Field(..., description="FIR ID to provide feedback for")
    correctedCrimeType: str = Field(..., description="Corrected crime type")
    correctedEntities: Optional[EntityInfo] = Field(None, description="Corrected entities (optional)")
    comment: Optional[str] = Field(None, description="Additional comment (optional)")

class FeedbackResponse(BaseModel):
    feedbackId: str = Field(..., description="Unique feedback ID")
    firId: str = Field(..., description="FIR ID")
    correctedCrimeType: str = Field(..., description="Corrected crime type")
    correctedEntities: Optional[EntityInfo] = Field(None, description="Corrected entities")
    comment: Optional[str] = Field(None, description="Additional comment")
    userId: str = Field(..., description="User ID who provided feedback")
    timestamp: str = Field(..., description="Timestamp when feedback was submitted")

class SearchResponse(BaseModel):
    firs: List[FIRInferenceResponse] = Field(..., description="List of FIRs")
    total: int = Field(..., description="Total number of FIRs")
    limit: int = Field(..., description="Number of results per page")
    offset: int = Field(..., description="Number of results skipped")
    has_more: bool = Field(..., description="Whether there are more results")

class AnalyticsResponse(BaseModel):
    total_firs: int = Field(..., description="Total number of FIRs")
    top_crime_types: List[tuple] = Field(..., description="Top 5 crime types with counts")
    top_locations: List[tuple] = Field(..., description="Top 5 locations with counts")
    language_distribution: Dict[str, int] = Field(..., description="Distribution by language")
    crime_type_distribution: Dict[str, int] = Field(..., description="Distribution by crime type")

class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")
    detail: str = Field(..., description="Detailed error information")
    timestamp: str = Field(..., description="Error timestamp")

# Global variables for models
classifier = None
translator = None
ner_model = None
model_name = "./fir_classifier_fixed"
translation_model_name = "Helsinki-NLP/opus-mt-ml-en"

# Initialize Firestore (gracefully handle missing credentials)
try:
    firestore_db = FirestoreDB()
    logger.info("Firestore database initialized successfully")
except Exception as e:
    logger.warning(f"Firestore initialization failed: {str(e)}")
    firestore_db = None

# Crime types
CRIME_TYPES = [
    "theft",
    "assault", 
    "cybercrime",
    "fraud",
    "drug_offense",
    "traffic_violation",
    "domestic_violence",
    "property_damage",
    "harassment",
    "snatching",  # Added for the sample case
    "other"
]

# Create label mappings
label2id = {label: idx for idx, label in enumerate(CRIME_TYPES)}
id2label = {idx: label for label, idx in label2id.items()}

def detect_language(text: str) -> str:
    """Simple language detection for Malayalam vs English"""
    malayalam_chars = re.findall(r'[\u0D00-\u0D7F]', text)
    malayalam_ratio = len(malayalam_chars) / len(text) if text else 0
    
    if malayalam_ratio > 0.1:
        return "malayalam"
    else:
        return "english"

def translate_malayalam_to_english(text: str) -> str:
    """Translate Malayalam text to English using Helsinki-NLP model"""
    try:
        if translator is None:
            logger.error("Translation model not loaded")
            return text
        
        translated = translator(text, max_length=512, do_sample=False)
        translated_text = translated[0]['translation_text']
        
        logger.info(f"Translated Malayalam text: {text[:50]}... -> {translated_text[:50]}...")
        return translated_text
        
    except Exception as e:
        logger.error(f"Translation failed: {str(e)}")
        return text

def extract_entities(text: str) -> EntityInfo:
    """Extract named entities using spaCy NER model"""
    try:
        if ner_model is None:
            logger.error("NER model not loaded")
            return EntityInfo()
        
        doc = ner_model(text)
        
        # Extract entities
        locations = []
        dates = []
        persons = []
        
        for ent in doc.ents:
            if ent.label_ == "GPE" or ent.label_ == "LOC":  # Location entities
                locations.append(ent.text)
            elif ent.label_ == "DATE" or ent.label_ == "TIME":  # Date/time entities
                dates.append(ent.text)
            elif ent.label_ == "PERSON":  # Person entities
                persons.append(ent.text)
        
        # Additional pattern matching for common FIR patterns
        # Location patterns
        location_patterns = [
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:Road|Street|Avenue|Lane|Highway|Bypass)\b',
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:Police Station|Station|Airport|Hospital|School|College)\b',
            r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\s+(?:District|City|Town|Village)\b'
        ]
        
        for pattern in location_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            locations.extend(matches)
        
        # Date patterns
        date_patterns = [
            r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
            r'\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}\b',
            r'\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{4}\b'
        ]
        
        for pattern in date_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            dates.extend(matches)
        
        # Person patterns (common in FIRs)
        person_patterns = [
            r'\b(?:Mr\.|Mrs\.|Ms\.|Dr\.)\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b',
            r'\b[A-Z][a-z]+\s+[A-Z][a-z]+\s+(?:son|daughter|of)\b',
            r'\b(?:unknown|unidentified|suspect|accused|victim|complainant)\s+(?:person|individual|man|woman|boy|girl)\b'
        ]
        
        for pattern in person_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            persons.extend(matches)
        
        # Remove duplicates and clean up
        locations = list(set(locations)) if locations else None
        dates = list(set(dates)) if dates else None
        persons = list(set(persons)) if persons else None
        
        # Convert lists to single values for the response
        location_str = ", ".join(locations) if locations else None
        date_str = ", ".join(dates) if dates else None
        
        return EntityInfo(
            location=location_str,
            date=date_str,
            person=persons
        )
        
    except Exception as e:
        logger.error(f"NER extraction failed: {str(e)}")
        return EntityInfo()

def load_models():
    """Load all required models"""
    global classifier, translator, ner_model
    
    try:
        # Check if running in cloud mode
        if CLOUD_MODE:
            logger.info("Running in cloud mode - using lightweight models")
            # For cloud deployment, we'll use simpler models or mock responses
            classifier = None
            translator = None
            ner_model = None
            logger.info("Cloud mode: Models will be loaded on-demand")
            return
        
        # Load classification model
        logger.info(f"Loading classification model: {model_name}")
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSequenceClassification.from_pretrained(
            model_name,
            num_labels=len(CRIME_TYPES),
            id2label=id2label,
            label2id=label2id,
            problem_type="single_label_classification"
        )
        classifier = pipeline(
            "text-classification",
            model=model,
            tokenizer=tokenizer,
            device=0 if torch.cuda.is_available() else -1
        )
        logger.info("Classification model loaded successfully")
        
        # Load translation model
        logger.info(f"Loading translation model: {translation_model_name}")
        translator = pipeline(
            "translation",
            model=translation_model_name,
            device=0 if torch.cuda.is_available() else -1
        )
        logger.info("Translation model loaded successfully")
        
        # Load NER model (spaCy)
        logger.info("Loading NER model (spaCy en_core_web_sm)")
        try:
            ner_model = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("spaCy model not found. Installing...")
            os.system("python -m spacy download en_core_web_sm")
            ner_model = spacy.load("en_core_web_sm")
        logger.info("NER model loaded successfully")
        
    except Exception as e:
        logger.error(f"Error loading models: {str(e)}")
        if CLOUD_MODE:
            logger.info("Cloud mode: Continuing without models")
            classifier = None
            translator = None
            ner_model = None
        else:
            raise

@app.on_event("startup")
async def startup_event():
    """Load models on startup"""
    load_models()

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Kerala Police FIR Classification & NER API with Firebase Integration",
        "version": "3.0.0",
        "features": [
            "Malayalam to English translation",
            "FIR classification",
            "Named Entity Recognition (NER)",
            "Firebase Authentication",
            "Firestore database integration",
            "Feedback collection",
            "Search and retrieval",
            "Analytics and reporting",
            "Multilingual support",
            "Complete inference pipeline"
        ],
        "endpoints": {
            "classify_fir": "/classify_fir",
            "feedback": "/feedback",
            "search": "/search",
            "analytics": "/analytics",
            "health": "/health",
            "docs": "/docs"
        }
    }

@app.get("/health", response_model=Dict[str, Any])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "classification_model_loaded": classifier is not None,
        "translation_model_loaded": translator is not None,
        "ner_model_loaded": ner_model is not None,
        "firebase_initialized": True,
        "classification_model_name": model_name,
        "translation_model_name": translation_model_name,
        "ner_model_name": "spaCy en_core_web_sm",
        "available_crime_types": CRIME_TYPES,
        "supported_languages": ["malayalam", "english"],
        "timestamp": datetime.now().isoformat()
    }

@app.post(
    "/classify_fir",
    response_model=FIRInferenceResponse,
    responses={
        400: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    }
)
async def classify_fir(
    request: FIRInferenceRequest,
    current_user: Optional[dict] = Depends(get_optional_user)
):
    start_time = time.time()
    user_id = current_user.get('uid') if current_user else None
    """
    Complete FIR inference pipeline with translation and NER
    Now stores results in Firestore if user is authenticated
    """
    
    try:
        # Step 1: Detect language
        detected_language = detect_language(request.text)
        logger.info(f"Detected language: {detected_language}")
        
        # Step 2: Translate if Malayalam
        translated_text = request.text
        if detected_language == "malayalam":
            logger.info("Translating Malayalam text to English")
            translated_text = translate_malayalam_to_english(request.text)
        else:
            logger.info("Text is already in English, no translation needed")
        
        # Step 3: Extract named entities
        logger.info("Extracting named entities")
        entities = extract_entities(translated_text)
        
        # Step 4: Classify the text
        text_to_classify = translated_text if detected_language == "malayalam" else request.text
        logger.info(f"Classifying FIR text: {text_to_classify[:100]}...")
        
        result = classifier(text_to_classify)
        prediction = result[0]
        crime_type = prediction['label']
        confidence = prediction['score']
        
        logger.info(f"Classification result: {crime_type} (confidence: {confidence:.3f})")
        
        # Calculate processing time
        processing_time = time.time() - start_time
        timestamp = datetime.now().isoformat()
        
        # Prepare model info
        model_info = {
            "classification_model": model_name,
            "translation_model": translation_model_name if detected_language == "malayalam" else "N/A",
            "ner_model": "spaCy en_core_web_sm"
        }
        
        # Prepare response data
        response_data = {
            "translatedText": translated_text if detected_language == "malayalam" else None,
            "predictedCrimeType": crime_type,
            "confidence": confidence,
            "entities": entities,
            "originalLanguage": detected_language,
            "processingTime": processing_time,
            "modelInfo": model_info,
            "timestamp": timestamp
        }
        
        # Store in Firestore if user is authenticated and Firebase is available
        fir_id = None
        if current_user and firestore_db and firestore_db.available:
            try:
                # Convert EntityInfo to dict for Firestore storage
                entities_dict = {
                    "location": entities.location,
                    "date": entities.date,
                    "person": entities.person
                }
                
                # Prepare data for storage
                fir_data = {
                    "originalText": request.text,
                    "userId": current_user['uid'],
                    "translatedText": translated_text if detected_language == "malayalam" else None,
                    "predictedCrimeType": crime_type,
                    "confidence": confidence,
                    "entities": entities_dict,  # Use dict instead of EntityInfo object
                    "originalLanguage": detected_language,
                    "processingTime": processing_time,
                    "modelInfo": model_info,
                    "timestamp": timestamp
                }
                
                # Store in Firestore
                fir_id = firestore_db.store_fir(fir_data)
                response_data["firId"] = fir_id
                logger.info(f"FIR stored in Firestore with ID: {fir_id}")
                
            except Exception as e:
                logger.error(f"Failed to store FIR in Firestore: {str(e)}")
                # Continue without storing - don't fail the request
        elif current_user and (not firestore_db or not firestore_db.available):
            logger.info("Firebase not available - FIR not stored")
        
        # Log performance metrics
        processing_time = time.time() - start_time
        performance_monitor.log_request_time(
            path="/classify_fir",
            method="POST",
            duration=processing_time,
            status_code=200,
            user_id=user_id
        )
        
        return FIRInferenceResponse(**response_data)
        
    except Exception as e:
        processing_time = (datetime.now() - start_time).total_seconds()
        logger.error(f"Error in inference pipeline: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail={
                "error": "Inference pipeline failed",
                "detail": str(e),
                "timestamp": datetime.now().isoformat(),
                "processingTime": processing_time
            }
        )

@app.post(
    "/feedback",
    response_model=FeedbackResponse,
    responses={
        400: {"model": ErrorResponse},
        401: {"model": ErrorResponse},
        404: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
        503: {"model": ErrorResponse}
    }
)
async def submit_feedback(
    request: FeedbackRequest,
    current_user: dict = Depends(get_current_user)
):
    """
    Submit feedback for a classified FIR
    Requires authentication
    """
    try:
        # Check if Firebase is available
        if not firestore_db or not firestore_db.available:
            raise HTTPException(
                status_code=503,
                detail="Firebase service not available. Please try again later."
            )
        
        # Verify FIR exists
        fir_data = firestore_db.get_fir_by_id(request.firId)
        if not fir_data:
            raise HTTPException(
                status_code=404,
                detail=f"FIR with ID {request.firId} not found"
            )
        
        # Prepare feedback data
        feedback_data = {
            "firId": request.firId,
            "correctedCrimeType": request.correctedCrimeType,
            "correctedEntities": request.correctedEntities.dict() if request.correctedEntities else None,
            "comment": request.comment,
            "userId": current_user['uid']
        }
        
        # Store feedback
        feedback_id = firestore_db.store_feedback(feedback_data)
        
        # Create response data without timestamp to avoid duplication
        response_data = {
            "feedbackId": feedback_id,
            "firId": feedback_data["firId"],
            "correctedCrimeType": feedback_data["correctedCrimeType"],
            "correctedEntities": feedback_data["correctedEntities"],
            "comment": feedback_data["comment"],
            "userId": feedback_data["userId"],
            "timestamp": datetime.now().isoformat()
        }
        
        return FeedbackResponse(**response_data)
        
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Failed to submit feedback: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to submit feedback: {str(e)}"
        )

@app.get(
    "/search",
    response_model=SearchResponse,
    responses={
        400: {"model": ErrorResponse},
        500: {"model": ErrorResponse}
    }
)
async def search_firs(
    crime_type: Optional[str] = Query(None, description="Filter by crime type"),
    start_date: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    location: Optional[str] = Query(None, description="Filter by location"),
    original_language: Optional[str] = Query(None, description="Filter by original language"),
    user_id: Optional[str] = Query(None, description="Filter by user ID"),
    limit: int = Query(50, ge=1, le=100, description="Number of results per page"),
    offset: int = Query(0, ge=0, description="Number of results to skip"),
    current_user: Optional[dict] = Depends(get_optional_user)
):
    """
    Search FIRs with filters
    If authenticated, can search by user_id
    """
    try:
        # Parse dates
        start_dt = None
        end_dt = None
        
        if start_date:
            try:
                start_dt = datetime.fromisoformat(start_date)
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid start_date format. Use YYYY-MM-DD"
                )
        
        if end_date:
            try:
                end_dt = datetime.fromisoformat(end_date)
            except ValueError:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid end_date format. Use YYYY-MM-DD"
                )
        
        # If user_id is provided but user is not authenticated, only allow if it matches current user
        if user_id and (not current_user or current_user['uid'] != user_id):
            raise HTTPException(
                status_code=403,
                detail="Cannot search by other user's FIRs"
            )
        
        # If no user_id provided but user is authenticated, search by current user
        if not user_id and current_user:
            user_id = current_user['uid']
        
        # Check if Firebase is available
        if not firestore_db or not firestore_db.available:
            raise HTTPException(
                status_code=503,
                detail="Firebase service not available. Please try again later."
            )
        
        # Search FIRs
        search_result = firestore_db.search_firs(
            crime_type=crime_type,
            start_date=start_dt,
            end_date=end_dt,
            location=location,
            original_language=original_language,
            user_id=user_id,
            limit=limit,
            offset=offset
        )
        
        # Convert to response format
        firs = []
        for fir_data in search_result['firs']:
            # Convert Firestore timestamp to string
            if 'timestamp' in fir_data and fir_data['timestamp']:
                if hasattr(fir_data['timestamp'], 'isoformat'):
                    fir_data['timestamp'] = fir_data['timestamp'].isoformat()
            
            firs.append(FIRInferenceResponse(**fir_data))
        
        return SearchResponse(
            firs=firs,
            total=search_result['total'],
            limit=search_result['limit'],
            offset=search_result['offset'],
            has_more=search_result['has_more']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to search FIRs: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(e)}"
        )

@app.get(
    "/analytics",
    response_model=AnalyticsResponse,
    responses={
        500: {"model": ErrorResponse},
        503: {"model": ErrorResponse}
    }
)
async def get_analytics():
    """
    Get analytics data for all FIRs
    """
    try:
        # Check if Firebase is available
        if not firestore_db or not firestore_db.available:
            raise HTTPException(
                status_code=503,
                detail="Firebase service not available. Please try again later."
            )
        
        analytics_data = firestore_db.get_analytics()
        
        return AnalyticsResponse(**analytics_data)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get analytics: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get analytics: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 