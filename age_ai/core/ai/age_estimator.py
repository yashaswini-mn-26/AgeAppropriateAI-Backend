import re
import math

# very common words (lower grades use these more)
COMMON_WORDS = set([
    "the", "is", "was", "and", "a", "to", "in", "of", "it", "on",
    "he", "she", "they", "I", "you", "we"
])

def tokenize_sentences(text):
    return re.split(r'[.!?]+', text)

def tokenize_words(text):
    return re.findall(r'\b\w+\b', text.lower())

def estimate_grade(story_text: str):
    sentences = tokenize_sentences(story_text)
    words = tokenize_words(story_text)

    if not words:
        return {
            "estimated_grade": 1,
            "confidence": 0.2
        }

    sentence_count = max(len(sentences), 1)
    word_count = len(words)

    avg_sentence_length = word_count / sentence_count

    complex_words = [w for w in words if len(w) > 6]
    complex_ratio = len(complex_words) / word_count

    rare_words = [w for w in words if w not in COMMON_WORDS]
    vocab_richness = len(set(rare_words)) / len(set(words))

    # ---- scoring ----
    score = (
        avg_sentence_length * 0.4 +
        complex_ratio * 10 +
        vocab_richness * 5
    )

    # ---- map score to grade ----
    if score < 6:
        grade = 1
    elif score < 8:
        grade = 2
    elif score < 10:
        grade = 3
    elif score < 12:
        grade = 4
    elif score < 14:
        grade = 5
    elif score < 16:
        grade = 6
    elif score < 18:
        grade = 7
    elif score < 20:
        grade = 8
    elif score < 22:
        grade = 9
    elif score < 24:
        grade = 10
    elif score < 26:
        grade = 11
    else:
        grade = 12

    confidence = min(0.95, 0.4 + score / 30)

    return {
        "estimated_grade": grade,
        "confidence": round(confidence, 2),
        "signals": {
            "avg_sentence_length": round(avg_sentence_length, 2),
            "vocab_richness": round(vocab_richness, 2),
            "complex_word_ratio": round(complex_ratio, 2)
        }
    }
