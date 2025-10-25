# utils/classifier.py
import dateparser
import re

def extract_dates(text):
    """Extract and normalize all date/time mentions."""
    found_dates = []
    for match in re.findall(r"\b(?:\d{1,2}\s*\w+\s*\d{2,4}|\w+\s*\d{4})\b", text):
        parsed = dateparser.parse(match)
        if parsed:
            found_dates.append(parsed.date().isoformat())
    return list(set(found_dates))

def classify_emotions(text):
    """Rough keyword-based sentiment classifier (simple hackathon-level)."""
    text = text.lower()
    if any(x in text for x in ["happy", "smile", "love", "fun", "joy"]):
        return "Positive"
    elif any(x in text for x in ["sad", "cry", "miss", "alone", "pain"]):
        return "Emotional / Nostalgic"
    elif any(x in text for x in ["angry", "fight", "hate", "argument"]):
        return "Negative / Conflict"
    else:
        return "Neutral"

def summarize_meta(text):
    return {
        "dates": extract_dates(text),
        "emotion": classify_emotions(text),
        "length": len(text.split())
    }
