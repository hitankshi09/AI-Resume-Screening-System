from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_similarity(resume, job):

    embeddings = model.encode([resume, job])

    resume_embedding = embeddings[0]
    job_embedding = embeddings[1]

    score = cosine_similarity(
        [resume_embedding],
        [job_embedding]
    )[0][0]

    return score * 100

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_similarity(resume, job):

    embeddings = model.encode([resume, job])

    resume_embedding = embeddings[0]
    job_embedding = embeddings[1]

    score = cosine_similarity(
        [resume_embedding],
        [job_embedding]
    )[0][0]

    return score * 100