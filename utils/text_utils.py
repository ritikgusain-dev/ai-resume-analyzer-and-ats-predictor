import re


def clean_text(text):
    # Remove extra spaces and newlines
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    # Keep only letters, numbers, and simple punctuation
    text = re.sub(r"[^A-Za-z0-9\s\-\.\,\/]+", " ", text)
    return text.lower().strip()


def tokenize_text(text):
    # Split text into tokens by spaces
    return [token for token in text.split(" ") if token]


def detect_sections(text):
    # Check for presence of resume sections
    lower = text.lower()
    return {
        "skills": "skills" in lower,
        "education": "education" in lower,
        "experience": "experience" in lower,
        "projects": "project" in lower,
    }
