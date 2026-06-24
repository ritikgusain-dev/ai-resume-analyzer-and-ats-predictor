from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
import numpy as np

MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def extract_keywords(resume_text, jd_text, top_n=10):
    # Use TF-IDF to find common terms from resume and job description
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=100)
    documents = [resume_text, jd_text]
    tfidf = vectorizer.fit_transform(documents)
    scores = np.asarray(tfidf.sum(axis=0)).ravel()
    terms = vectorizer.get_feature_names_out()
    top_indices = np.argsort(scores)[::-1][:top_n]
    return [terms[i] for i in top_indices if terms[i]]


def calculate_semantic_similarity(resume_text, jd_text):
    # Generate embeddings and compare with cosine similarity
    embeddings = MODEL.encode([resume_text, jd_text], convert_to_numpy=True, normalize_embeddings=True)
    similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    return float(similarity)


def calculate_ats_score(skill_match, keywords, sections, semantic_similarity):
    # Combine skill, keyword, section, and semantic scores
    section_score = sum(1 for present in sections.values() if present) / len(sections)
    keyword_score = min(1.0, len(keywords) / 10)
    score = (
        skill_match * 0.4 +
        keyword_score * 0.2 +
        section_score * 0.2 +
        semantic_similarity * 0.2
    ) * 100
    return int(round(score))


def build_feedback(skill_match, keywords, sections, semantic_similarity):
    # Create simple feedback and suggestions
    feedback = []
    suggestions = []

    if skill_match < 0.5:
        feedback.append("Low coverage of job skills.")
        suggestions.append("Add more relevant skills from the job description.")
    else:
        feedback.append("Good skill coverage for the job.")

    if sections["skills"]:
        feedback.append("Skills section is included.")
    else:
        suggestions.append("Add a clear skills section in the resume.")

    if semantic_similarity < 0.5:
        suggestions.append("Use more job-related phrases in resume content.")
    else:
        feedback.append("Resume is semantically aligned with the job description.")

    if len(keywords) < 5:
        suggestions.append("Include more keywords from the job description.")

    return {"resume_feedback": feedback, "suggestions": suggestions}
