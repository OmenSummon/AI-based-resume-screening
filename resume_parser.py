# resume_parser.py

import re
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

def clean_text(text):
    """
    Clean and preprocess resume or job description text.
    """
    if not isinstance(text, str):
        return ""
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    # Keep only alphanumeric and spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    # Lowercase
    text = text.lower()
    # Tokenize
    tokens = word_tokenize(text)
    # Remove stopwords and short tokens
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    return ' '.join(tokens)

def extract_resume_data_from_text(resume_text, candidate_id):
    """
    Cleans resume text and returns candidate name.
    """
    cleaned_text = clean_text(resume_text)
    candidate_name = f"Candidate_{candidate_id}"
    return cleaned_text, candidate_name