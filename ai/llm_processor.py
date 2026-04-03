import re
from collections import Counter

def detect_document_type(text):
    text_lower = text.lower()

    if "invoice" in text_lower:
        return "Invoice"
    if "resume" in text_lower or "curriculum vitae" in text_lower:
        return "Resume"
    if "assignment" in text_lower:
        return "Assignment"
    if "report" in text_lower:
        return "Report"

    return "General Document"


def extract_key_points(text):
    sentences = re.split(r'[.!?]\s+', text)
    return sentences[:5]


def extract_entities(text):
    words = re.findall(r'\b[A-Z][a-z]+\b', text)
    common = Counter(words).most_common(5)
    return [w[0] for w in common]


def simple_summary(text):
    sentences = re.split(r'[.!?]\s+', text)
    return " ".join(sentences[:3])


def sentiment(text):
    positive_words = ["good", "great", "excellent", "success", "positive"]
    negative_words = ["bad", "poor", "fail", "negative"]

    score = 0
    for word in positive_words:
        if word in text.lower():
            score += 1
    for word in negative_words:
        if word in text.lower():
            score -= 1

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    return "Neutral"


def analyze_text_with_llm(text):
    return {
        "document_type": detect_document_type(text),
        "summary": simple_summary(text),
        "key_points": extract_key_points(text),
        "entities": extract_entities(text),
        "sentiment": sentiment(text)
    }