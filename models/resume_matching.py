from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def semantic_similarity_score(
    resume_text,
    job_description
):

    documents = [
        resume_text,
        job_description
    ]

    tfidf = TfidfVectorizer(
        max_features=5000
    )

    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    return similarity[0][0] * 100