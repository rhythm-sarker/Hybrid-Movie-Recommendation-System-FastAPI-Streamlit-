import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

movies_df = None
similarity = None

def initialize_recommender(df: pd.DataFrame):
    global movies_df, similarity

    movies_df = df.copy()

    tfidf = TfidfVectorizer(stop_words="english")
    tfidf_matrix = tfidf.fit_transform(movies_df["tags"])

    similarity = cosine_similarity(tfidf_matrix)

def hybrid_recommend(movie: str, user_ratings: dict, alpha: float = 0.7, top_n: int = 5):
    idx = movies_df[movies_df["title"] == movie].index[0]

    content_scores = similarity[idx]

    rating_scores = np.zeros(len(movies_df))
    for i, title in enumerate(movies_df["title"]):
        if title in user_ratings:
            rating_scores[i] = user_ratings[title] / 5  # normalize

    final_score = alpha * content_scores + (1 - alpha) * rating_scores

    ranked = sorted(
        enumerate(final_score),
        key=lambda x: x[1],
        reverse=True
    )[1:top_n+1]

    return [
        {
            "movie_id": int(movies_df.iloc[i]["movie_id"]),
            "title": movies_df.iloc[i]["title"]
        }
        for i, _ in ranked
    ]