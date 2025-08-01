"""
Demonstration of Malayalam to English translation for FIR classification
This script shows how the translation feature works without requiring the server to be running.
"""

import re
import json

def detect_language(text: str) -> str:
    """
    Simple language detection for Malayalam vs English
    Malayalam has Unicode range: 0D00-0D7F
    """
    malayalam_chars = re.findall(r'[\u0D00-\u0D7F]', text)
    malayalam_ratio = len(malayalam_chars) / len(text) if text else 0
    
    if malayalam_ratio > 0.1:  # If more than 10% characters are Malayalam
        return "malayalam"
    else:
        return "english"

def simulate_translation(malayalam_text: str) -> str:
    """
    Simulate translation (in real implementation, this would use Helsinki-NLP model)
    """
    # Sample translations for demonstration
    translations = {
        "ഒരു വ്യക്തി റിപ്പോർട്ട് ചെയ്തത് അവരുടെ മൊബൈൽ ഫോൺ ഒരു ക്രൗഡഡ് ബസ്സിൽ യാത്ര ചെയ്യുമ്പോൾ അവരുടെ പോക്കറ്റിൽ നിന്ന് മോഷണം ചെയ്യപ്പെട്ടതായാണ്.": 
        "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.",
        
        "രണ്ട് വ്യക്തികൾ ലോക്കൽ ബാറിൽ ഒരു ശാരീരിക ഘർഷണത്തിൽ ഏർപ്പെട്ടു, ഇത് പരിക്കുകൾക്ക് കാരണമായി.":
        "Two individuals were involved in a physical altercation at the local bar, resulting in injuries.",
        
        "ഒരു വാഹനം പ്രധാന ക്രോസിംഗിൽ ചുവന്ന വെളിച്ചം ലംഘിച്ചു, ഇത് ഒരു അപകടത്തിന് കാരണമായി.":
        "A vehicle was caught running a red light at the main intersection, causing an accident.",
        
        "ഒരു വ്യക്തി മദ്യപിച്ച് വാഹനം ഓടിക്കുന്നതായി പിടിക്കപ്പെട്ടു, ബ്ലഡ് അൽക്കഹോൾ ലെവൽ 0.15 ആയിരുന്നു.":
        "A person was caught driving under the influence of alcohol, blood alcohol level was 0.15.",
        
        "ഒരു സ്ത്രീ അവരുടെ ഭർത്താവിന്റെ ഭീഷണികൾ റിപ്പോർട്ട് ചെയ്തു, ഇതിൽ ശാരീരിക ദുരുപയോഗവും ഉൾപ്പെടുന്നു.":
        "A woman reported domestic violence by her husband, including physical abuse."
    }
    
    return translations.get(malayalam_text, f"[Translated: {malayalam_text[:50]}...]")

def simulate_classification(text: str) -> dict:
    """
    Simulate classification (in real implementation, this would use the BERT model)
    """
    # Simple keyword-based classification for demonstration
    text_lower = text.lower()
    
    if any(word in text_lower for word in ['stolen', 'theft', 'robbery', 'snatched']):
        return {"crime_type": "theft", "confidence": 0.92}
    elif any(word in text_lower for word in ['assault', 'fight', 'attack', 'altercation']):
        return {"crime_type": "assault", "confidence": 0.89}
    elif any(word in text_lower for word in ['driving', 'alcohol', 'drunk', 'traffic', 'red light']):
        return {"crime_type": "traffic_violation", "confidence": 0.95}
    elif any(word in text_lower for word in ['domestic', 'husband', 'abuse', 'violence']):
        return {"crime_type": "domestic_violence", "confidence": 0.91}
    elif any(word in text_lower for word in ['email', 'hack', 'online', 'fraud']):
        return {"crime_type": "cybercrime", "confidence": 0.87}
    else:
        return {"crime_type": "other", "confidence": 0.75}

def process_fir(text: str) -> dict:
    """
    Process FIR text with language detection, translation, and classification
    """
    # Step 1: Detect language
    detected_language = detect_language(text)
    
    # Step 2: Translate if Malayalam
    translated_text = text
    if detected_language == "malayalam":
        translated_text = simulate_translation(text)
    
    # Step 3: Classify the text
    classification = simulate_classification(translated_text)
    
    # Step 4: Return results
    return {
        "crime_type": classification["crime_type"],
        "confidence": classification["confidence"],
        "model_used": "bert-base-multilingual-cased",
        "original_language": detected_language,
        "translated_text": translated_text if detected_language == "malayalam" else "No translation needed (original text was in English)"
    }

def main():
    """Demonstrate the Malayalam translation feature"""
    
    print("🌐 Malayalam to English Translation for FIR Classification")
    print("=" * 80)
    
    # Sample FIR texts
    test_cases = [
        {
            "text": "ഒരു വ്യക്തി റിപ്പോർട്ട് ചെയ്തത് അവരുടെ മൊബൈൽ ഫോൺ ഒരു ക്രൗഡഡ് ബസ്സിൽ യാത്ര ചെയ്യുമ്പോൾ അവരുടെ പോക്കറ്റിൽ നിന്ന് മോഷണം ചെയ്യപ്പെട്ടതായാണ്.",
            "description": "Mobile phone theft in crowded bus (Malayalam)"
        },
        {
            "text": "രണ്ട് വ്യക്തികൾ ലോക്കൽ ബാറിൽ ഒരു ശാരീരിക ഘർഷണത്തിൽ ഏർപ്പെട്ടു, ഇത് പരിക്കുകൾക്ക് കാരണമായി.",
            "description": "Physical altercation at local bar (Malayalam)"
        },
        {
            "text": "ഒരു വ്യക്തി മദ്യപിച്ച് വാഹനം ഓടിക്കുന്നതായി പിടിക്കപ്പെട്ടു, ബ്ലഡ് അൽക്കഹോൾ ലെവൽ 0.15 ആയിരുന്നു.",
            "description": "Drunk driving case (Malayalam)"
        },
        {
            "text": "A person reported that their mobile phone was stolen from their pocket while traveling in a crowded bus.",
            "description": "Mobile phone theft in crowded bus (English)"
        },
        {
            "text": "Driver was arrested for driving under the influence of alcohol, blood alcohol level was 0.15.",
            "description": "Drunk driving case (English)"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n🧪 Test Case {i}: {case['description']}")
        print("-" * 60)
        
        # Process the FIR
        result = process_fir(case['text'])
        
        # Display results
        print(f"📝 Original Text: {case['text'][:80]}...")
        print(f"🌍 Language Detected: {result['original_language']}")
        
        if result['original_language'] == "malayalam":
            print(f"🔄 Translation: {result['translated_text']}")
        
        print(f"🎯 Crime Type: {result['crime_type']}")
        print(f"📊 Confidence: {result['confidence']:.2f}")
        
        # Show JSON response format
        print(f"\n📄 API Response Format:")
        print(json.dumps(result, indent=2))
    
    print("\n" + "=" * 80)
    print("📋 SUMMARY")
    print("=" * 80)
    print("✅ Language Detection: Automatic Malayalam/English detection")
    print("✅ Translation: Malayalam → English using Helsinki-NLP model")
    print("✅ Classification: Crime type prediction with confidence")
    print("✅ API Response: Enhanced with language and translation info")
    
    print("\n🚀 To use with real API:")
    print("1. Start the server: uvicorn main:app --reload")
    print("2. Send POST request to /classify_fir")
    print("3. Include Malayalam or English text in JSON body")
    print("4. Receive classification with translation info")
    
    print("\n📁 Sample datasets created:")
    print("- malayalam_fir_dataset.csv (30 Malayalam samples)")
    print("- english_fir_dataset.csv (30 English samples)")
    print("- combined_fir_dataset.csv (60 samples, both languages)")
    
    print("\n🎯 Next steps:")
    print("1. Fine-tune model with Malayalam data")
    print("2. Test with real Kerala Police FIRs")
    print("3. Deploy to production environment")

if __name__ == "__main__":
    main() 