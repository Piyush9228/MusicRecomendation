import torch
from transformers import pipeline

def detect_emotion(text):
    try:
        classifier = pipeline("text-classification", model="bhadresh-savani/bert-base-uncased-emotion")
        result = classifier(text)[0]['label']
        return result.lower()
    except Exception:
        # Offline fallback: simple keyword match
        text_lower = text.lower()
        if "happy" in text_lower or "joy" in text_lower:
            return "happy"
        if "sad" in text_lower or "unhappy" in text_lower:
            return "sad"
        if "calm" in text_lower:
            return "calm"
        if "energy" in text_lower or "excited" in text_lower:
            return "energetic"
        return "melancholic"
