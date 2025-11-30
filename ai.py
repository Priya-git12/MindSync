# ai.py
"""
Lightweight Hugging Face wrappers. Keep these as placeholders: they attempt to load models
but fall back to simple heuristics if offline or models are too heavy.
"""
from transformers import pipeline
import logging

logger = logging.getLogger(__name__)

def load_sentiment_model():
    try:
        sentiment = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
        return sentiment
    except Exception as e:
        logger.warning(f"Sentiment model unavailable: {e}")
        return None

_SENT_MODEL = None

def analyze_emotion(text):
    global _SENT_MODEL
    if _SENT_MODEL is None:
        _SENT_MODEL = load_sentiment_model()
    if _SENT_MODEL:
        try:
            out = _SENT_MODEL(text[:512])
            return out  # list of dicts e.g. [{'label':'POSITIVE','score':0.99}]
        except Exception as e:
            logger.warning("Error running HF model: %s", e)
    # fallback heuristic
    score = 0.5
    if any(w in text.lower() for w in ["great","good","focused","love"]):
        return [{"label":"POSITIVE","score":0.9}]
    if any(w in text.lower() for w in ["tired","sad","bored","distracted"]):
        return [{"label":"NEGATIVE","score":0.8}]
    return [{"label":"NEUTRAL","score":0.6}]

def craft_motivation(name, streak, mood_label):
    # Simple text generator — replace with HF text-generation if desired
    lines = {
        "POSITIVE": [
            f"{name}, you're on a roll! Keep up the great streak — {streak} days 🔥",
            "Short focused sessions now will compound into big wins. You got this!"
        ],
        "NEGATIVE": [
            f"Hey {name}, gentle reminder — it's okay to take a break. One small step is progress.",
            "Try a 5 minute reset: stretch, breathe, and come back to a tiny task."
        ],
        "NEUTRAL": [
            f"{name}, steady progress wins. Let's plan a small, doable session now.",
        ]
    }
    return lines.get(mood_label, lines["NEUTRAL"])[0]
