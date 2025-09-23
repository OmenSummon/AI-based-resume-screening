# matcher.py

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load pre-trained BERT model
model = SentenceTransformer('all-MiniLM-L6-v2')

def jaccard_similarity(text1, text2):
    """Calculate Jaccard similarity between two texts."""
    set1 = set(text1.split())
    set2 = set(text2.split())
    intersection = set1.intersection(set2)
    union = set1.union(set2)
    return len(intersection) / len(union) if union else 0

def get_bert_embedding(text):
    """Get BERT embedding for a text."""
    return model.encode([text])[0]

def calculate_similarity(job_desc, resume_text):
    """
    Calculate combined similarity score using BERT (Cosine) + Jaccard.
    Returns: (final_score, cosine_score, jaccard_score)
    """
    # BERT Cosine Similarity
    job_emb = get_bert_embedding(job_desc)
    resume_emb = get_bert_embedding(resume_text)
    cosine_sim = cosine_similarity([job_emb], [resume_emb])[0][0]

    # Jaccard Similarity
    jaccard_sim = jaccard_similarity(job_desc, resume_text)

    # Weighted Average: 70% BERT, 30% Jaccard
    final_score = 0.7 * cosine_sim + 0.3 * jaccard_sim
    return final_score, cosine_sim, jaccard_sim