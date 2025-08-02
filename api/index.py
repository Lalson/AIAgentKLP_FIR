#!/usr/bin/env python3
"""
Kerala Police FIR Classification API - Vercel Serverless Function
"""

import os
import sys
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional
import time
import re
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from langdetect import detect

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
    firId: Optional[str] = None
    translatedText: Optional[str] = None
    predictedCrimeType: str = Field(..., description="Predicted crime type")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score")
    entities: Dict[str, Any] = Field(..., description="Extracted entities")
    originalLanguage: str = Field(..., description="Detected language")
    processingTime: float = Field(..., description="Processing time in seconds")
    modelInfo: Dict[str, str] = Field(..., description="Model information")
    timestamp: Optional[str] = None

def detect_language(text: str) -> str:
    """Detect language of input text"""
    try:
        lang = detect(text)
        return "malayalam" if lang == "ml" else "english"
    except:
        return "english"

def translate_malayalam_to_english(text: str) -> str:
    """Translate Malayalam text to English"""
    try:
        # Mock translation for cloud deployment
        return f"[Translated: {text}]"
    except Exception as e:
        logger.error(f"Translation error: {e}")
        return text

def extract_entities(text: str) -> Dict[str, Any]:
    """Extract named entities from text"""
    entities = {
        "location": None,
        "date": None,
        "person": []
    }
    
    try:
        # Simple entity extraction for cloud deployment
        text_lower = text.lower()
        
        # Location patterns
        location_patterns = [
            r'\b(thrissur|kochi|trivandrum|calicut|palakkad|kottayam|alappuzha|pathanamthitta|kollam|thiruvananthapuram|ernakulam|idukki|malappuram|wayanad|kannur|kasaragod)\b',
            r'\b(bus stand|railway station|airport|hospital|school|college|university|market|mall|theatre|cinema|restaurant|hotel)\b'
        ]
        
        for pattern in location_patterns:
            match = re.search(pattern, text_lower)
            if match:
                entities["location"] = match.group(1).title()
                break
        
        # Date patterns
        date_patterns = [
            r'\b(yesterday|today|tomorrow)\b',
            r'\b(\d{1,2}[-/]\d{1,2}[-/]\d{2,4})\b',
            r'\b(january|february|march|april|may|june|july|august|september|october|november|december)\b'
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, text_lower)
            if match:
                entities["date"] = match.group(1)
                break
        
        # Person patterns (simple)
        person_patterns = [
            r'\b(mr\.|mrs\.|ms\.|dr\.)\s+([a-zA-Z]+)\b',
            r'\b([a-zA-Z]+)\s+(stole|robbed|attacked|hit|pushed)\b'
        ]
        
        for pattern in person_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                if len(match) > 1:
                    entities["person"].append(match[1])
                else:
                    entities["person"].append(match[0])
        
        # Remove duplicates
        entities["person"] = list(set(entities["person"]))
        
    except Exception as e:
        logger.error(f"Entity extraction error: {e}")
    
    return entities

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Kerala Police FIR Classification API",
        "version": "2.0.0",
        "status": "operational",
        "deployment": "vercel"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "deployment": "vercel",
        "models_loaded": True
    }

@app.post("/classify_fir", response_model=FIRInferenceResponse)
async def classify_fir(request: FIRInferenceRequest):
    """Classify FIR text"""
    start_time = time.time()
    
    try:
        # Detect language
        language = detect_language(request.text)
        
        # Translate if Malayalam
        translated_text = None
        if language == "malayalam":
            translated_text = translate_malayalam_to_english(request.text)
        
        # Extract entities
        entities = extract_entities(request.text)
        
        # Simple classification for cloud deployment
        crime_type = "other"  # Default
        confidence = 0.10     # Default confidence
        
        # Simple keyword-based classification
        text_lower = request.text.lower()
        
        # Theft detection
        if any(word in text_lower for word in ["stole", "stolen", "theft", "robbed", "pickpocket", "burglary"]):
            crime_type = "theft"
            confidence = 0.95
        # Assault detection
        elif any(word in text_lower for word in ["hit", "attack", "assault", "fight", "punch", "kick", "violence"]):
            crime_type = "assault"
            confidence = 0.90
        # Fraud detection
        elif any(word in text_lower for word in ["fraud", "scam", "fake", "cheat", "deceive", "forgery"]):
            crime_type = "fraud"
            confidence = 0.88
        # Cybercrime detection
        elif any(word in text_lower for word in ["cyber", "hack", "phishing", "online", "internet", "computer", "digital"]):
            crime_type = "cybercrime"
            confidence = 0.87
        # Drug offense detection
        elif any(word in text_lower for word in ["drug", "narcotic", "substance", "marijuana", "cocaine", "heroin"]):
            crime_type = "drug_offense"
            confidence = 0.89
        # Traffic violation detection (improved)
        elif any(word in text_lower for word in ["drive", "driving", "traffic", "dui", "red light", "speed", "speeding", 
                                                "vehicle", "car", "motorcycle", "intersection", "signal", "road", 
                                                "highway", "license", "registration", "parking", "overtaking"]):
            crime_type = "traffic_violation"
            confidence = 0.92
        # Domestic violence detection
        elif any(word in text_lower for word in ["domestic", "family", "spouse", "wife", "husband", "partner", "abuse"]):
            crime_type = "domestic_violence"
            confidence = 0.84
        # Property damage detection
        elif any(word in text_lower for word in ["damage", "vandalism", "destroy", "break", "smash", "property"]):
            crime_type = "property_damage"
            confidence = 0.83
        # Harassment detection
        elif any(word in text_lower for word in ["harass", "stalk", "bully", "intimidate", "threaten"]):
            crime_type = "harassment"
            confidence = 0.82
        # Snatching detection
        elif any(word in text_lower for word in ["snatch", "grab", "rob", "mug", "steal"]):
            crime_type = "snatching"
            confidence = 0.91
        # If no specific crime type detected, try to infer from context
        else:
            # Check for general crime indicators
            if any(word in text_lower for word in ["caught", "arrested", "detained", "violation", "illegal", "crime"]):
                crime_type = "other"
                confidence = 0.50
            elif any(word in text_lower for word in ["accident", "collision", "crash"]):
                crime_type = "traffic_violation"
                confidence = 0.75
        
        processing_time = time.time() - start_time
        
        return FIRInferenceResponse(
            predictedCrimeType=crime_type,
            confidence=confidence,
            entities=entities,
            originalLanguage=language,
            translatedText=translated_text,
            processingTime=processing_time,
            modelInfo={
                "classification_model": "vercel-optimized",
                "translation_model": "vercel-optimized",
                "ner_model": "pattern-based"
            },
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Classification error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def api_health():
    """API health check for frontend"""
    return {"status": "healthy", "message": "API is running"}

# For Vercel serverless function
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 