# Thara (ثراء) - Emirati Fashion AI Sentiment Analyzer
# Created by Mahra Al Ali
# This tool analyzes sentiment and extracts trends from fashion-related text
# focused on Emirati and Arab luxury brands.

from collections import Counter
import re

# ── Brand Database ────────────────────────────────────────────────────────────
EMIRATI_BRANDS = [
    "ONORI", "Odeem", "Bouguessa", "Amani", "Rami Al Ali",
    "Ezra", "Modestwear", "Mouna Ayoubi", "Nadine Kanso"
]

# ── Sentiment Lexicon ─────────────────────────────────────────────────────────
POSITIVE_WORDS = [
    "elegant", "stunning", "luxurious", "beautiful", "innovative",
    "exquisite", "refined", "sophisticated", "timeless", "iconic",
    "breathtaking", "masterful", "unique", "exceptional", "inspiring",
    "authentic", "cultural", "heritage", "proud", "graceful"
]

NEGATIVE_WORDS = [
    "disappointing", "poor", "cheap", "outdated", "bland",
    "overpriced", "dull", "uninspired", "generic", "forgettable"
]

TREND_KEYWORDS = [
    "abaya", "modest", "embroidery", "gold", "heritage",
    "sustainable", "handcrafted", "traditional", "modern", "fusion",
    "Arabic", "Emirati", "Gulf", "luxury", "couture"
]

# ── Core Functions ────────────────────────────────────────────────────────────

def clean_text(text):
    """Convert text to lowercase and remove punctuation."""
    return re.sub(r'[^\w\s]', '', text.lower())

def analyze_sentiment(text):
    """
    Analyze the sentiment of a fashion review or description.
    Returns: Positive, Negative, or Neutral with a confidence score.
    """
    cleaned = clean_text(text)
    words = cleaned.split()

    positive_score = sum(1 for word in words if word in POSITIVE_WORDS)
    negative_score = sum(1 for word in words if word in NEGATIVE_WORDS)
    total = positive_score + negative_score

    if total == 0:
        return {"sentiment": "Neutral", "confidence": "N/A",
                "positive_hits": 0, "negative_hits": 0}

    confidence = round((max(positive_score, negative_score) / total) * 100)

    if positive_score > negative_score:
        sentiment = "Positive"
    elif negative_score > positive_score:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "confidence": f"{confidence}%",
        "positive_hits": positive_score,
        "negative_hits": negative_score
    }

def extract_trends(text):
    """
    Extract fashion trend keywords from a given text.
    Returns a ranked list of detected trends.
    """
    cleaned = clean_text(text)
    words = cleaned.split()
    found = [word for word in words if word in TREND_KEYWORDS]
    ranked = Counter(found).most_common()
    return ranked if ranked else [("No trend keywords detected", 0)]

def detect_brands(text):
    """
    Detect mentions of Emirati and Arab fashion brands in a text.
    """
    found = [brand for brand in EMIRATI_BRANDS if brand.lower() in text.lower()]
    return found if found else ["No known Emirati brands detected"]

def run_analysis(text):
    """
    Run a full analysis on a given fashion text input.
    Combines sentiment, trend, and brand detection.
    """
    print("\n" + "="*55)
    print("  THARA (ثراء) — Emirati Fashion AI Analyzer")
    print("="*55)
    print(f"\nInput Text:\n\"{text}\"\n")

    # Sentiment
    sentiment_result = analyze_sentiment(text)
    print("[ SENTIMENT ANALYSIS ]")
    print(f"  Result     : {sentiment_result['sentiment']}")
    print(f"  Confidence : {sentiment_result['confidence']}")
    print(f"  Positive signals : {sentiment_result['positive_hits']}")
    print(f"  Negative signals : {sentiment_result['negative_hits']}")

    # Trends
    print("\n[ TREND EXTRACTION ]")
    trends = extract_trends(text)
    for keyword, count in trends:
        print(f"  {keyword} (x{count})")

    # Brands
    print("\n[ BRAND DETECTION ]")
    brands = detect_brands(text)
    for brand in brands:
        print(f"  {brand}")

    print("\n" + "="*55 + "\n")

# ── Sample Runs ───────────────────────────────────────────────────────────────
if __name__ == "__main__":

    samples = [
        "ONORI's latest abaya collection is breathtaking. The embroidery is exquisite "
        "and the fusion of traditional Emirati heritage with modern couture is truly iconic.",

        "Bouguessa continues to deliver elegant and sophisticated modest fashion that "
        "feels both authentic and luxurious. A proud moment for Gulf designers.",

        "The collection was disappointing. Generic designs with no connection to "
        "Emirati culture. Overpriced and uninspired.",
    ]

    for sample in samples:
        run_analysis(sample)
