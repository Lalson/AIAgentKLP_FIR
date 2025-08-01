#!/usr/bin/env python3
"""
Kerala Police FIR Classification API - Simplified for Vercel
"""

import os
import logging
from datetime import datetime
from typing import Dict, Any, Optional
import time
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Kerala Police FIR Classification API",
    description="AI-powered FIR classification system",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class FIRInferenceRequest(BaseModel):
    text: str = Field(..., min_length=10, max_length=2000, description="FIR text to classify")

class FIRInferenceResponse(BaseModel):
    predictedCrimeType: str
    confidence: float
    entities: Dict[str, Any]
    originalLanguage: str
    processingTime: float
    modelInfo: Dict[str, str]
    timestamp: str

def detect_language(text: str) -> str:
    """Simple language detection"""
    # Simple rule-based language detection
    malayalam_chars = set('അആഇഈഉഊഋഎഏഐഒഓഔകഖഗഘങചഛജഝഞടഠഡഢണതഥദധനപഫബഭമയരലവശഷസഹളഴറ')
    if any(char in malayalam_chars for char in text):
        return "malayalam"
    return "english"

def classify_crime(text: str) -> tuple:
    """Classify crime type from text"""
    try:
        text_lower = text.lower()
        
        # Define crime patterns
        crime_patterns = {
            "theft": ["stolen", "theft", "robbery", "burglary", "pickpocket", "snatch", "കവർച്ച", "മോഷണം"],
            "assault": ["assault", "attack", "fight", "beaten", "injured", "violence", "ആക്രമണം", "മർദ്ദനം"],
            "cybercrime": ["hack", "cyber", "online", "internet", "email", "phishing", "ഹാക്ക്", "സൈബർ"],
            "fraud": ["fraud", "cheat", "scam", "fake", "deceive", "ചതി", "വഞ്ചന"],
            "drug_offense": ["drug", "narcotic", "marijuana", "cocaine", "substance", "മയക്കുമരുന്ന്", "ഡ്രഗ്"],
            "traffic_violation": ["traffic", "driving", "speed", "dui", "alcohol", "license", "ട്രാഫിക്", "വാഹനം"],
            "domestic_violence": ["domestic", "spouse", "husband", "wife", "family", "കുടുംബ", "ഭാര്യ"],
            "property_damage": ["damage", "vandalism", "destroy", "break", "graffiti", "നാശം", "നഷ്ടം"],
            "harassment": ["harass", "stalk", "threaten", "bully", "intimidate", "ശല്യപ്പെടുത്തൽ"],
            "other": ["noise", "suspicious", "complaint", "disturbance", "ശബ്ദ", "പരാതി"]
        }
        
        # Calculate scores
        scores = {}
        for crime_type, patterns in crime_patterns.items():
            score = sum(1 for pattern in patterns if pattern in text_lower)
            scores[crime_type] = score
        
        # Get the crime type with highest score
        if max(scores.values()) > 0:
            predicted_crime = max(scores, key=scores.get)
            confidence = min(0.8, max(scores.values()) / len(patterns))
        else:
            predicted_crime = "other"
            confidence = 0.1
        
        return predicted_crime, confidence
        
    except Exception as e:
        logger.error(f"Classification error: {e}")
        return "other", 0.1

def extract_entities(text: str) -> Dict[str, Any]:
    """Simple entity extraction"""
    return {
        "location": None,
        "date": None,
        "person": None
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Kerala Police FIR Classification API",
        "version": "2.0.0",
        "status": "operational",
        "supported_languages": ["malayalam", "english"],
        "documentation": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "available_crime_types": [
            "theft", "assault", "cybercrime", "fraud", "drug_offense",
            "traffic_violation", "domestic_violence", "property_damage",
            "harassment", "other"
        ],
        "supported_languages": ["malayalam", "english"],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/classify_fir", response_model=FIRInferenceResponse)
async def classify_fir(request: FIRInferenceRequest):
    """Classify FIR text and predict crime type"""
    start_time = time.time()
    
    try:
        # Step 1: Detect language
        detected_language = detect_language(request.text)
        logger.info(f"Detected language: {detected_language}")
        
        # Step 2: Extract entities
        entities = extract_entities(request.text)
        
        # Step 3: Classify crime
        crime_type, confidence = classify_crime(request.text)
        logger.info(f"Classification result: {crime_type} (confidence: {confidence:.3f})")
        
        # Calculate processing time
        processing_time = time.time() - start_time
        timestamp = datetime.now().isoformat()
        
        # Prepare model info
        model_info = {
            "classification_model": "rule-based-classifier",
            "translation_model": "N/A",
            "ner_model": "N/A"
        }
        
        return FIRInferenceResponse(
            predictedCrimeType=crime_type,
            confidence=confidence,
            entities=entities,
            originalLanguage=detected_language,
            processingTime=processing_time,
            modelInfo=model_info,
            timestamp=timestamp
        )
        
    except Exception as e:
        logger.error(f"Error in FIR classification: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to classify FIR: {str(e)}")

@app.get("/api/health")
async def api_health():
    """API health check for Vercel"""
    return {"status": "healthy", "message": "Kerala Police FIR API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000))) 