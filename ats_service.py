# ats_service.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_ats_score(resume, job_desc):
    documents = [resume, job_desc]
    
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform(documents)
    
    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    
    return round(score * 100, 2)