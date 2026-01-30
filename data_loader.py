import pandas as pd
import ast
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def load_and_process_data():
    movies = pd.read_csv(os.path.join(DATA_DIR, "tmdb_5000_movies.csv"))
    credits = pd.read_csv(os.path.join(DATA_DIR, "tmdb_5000_credits.csv"))

    movies = movies.merge(credits, on="title")

    def extract(obj):
        try:
            return " ".join(i["name"] for i in ast.literal_eval(obj))
        except:
            return ""

    movies["genres"] = movies["genres"].apply(extract)
    movies["keywords"] = movies["keywords"].apply(extract)

    movies["cast"] = movies["cast"].apply(
        lambda x: " ".join(i["name"] for i in ast.literal_eval(x)[:3]) if isinstance(x, str) else ""
    )

    movies["crew"] = movies["crew"].apply(
        lambda x: " ".join(i["name"] for i in ast.literal_eval(x) if i["job"] == "Director")
        if isinstance(x, str) else ""
    )

    movies["overview"] = movies["overview"].fillna("")

    movies["tags"] = (
        movies["overview"] + " " +
        movies["genres"] + " " +
        movies["keywords"] + " " +
        movies["cast"] + " " +
        movies["crew"]
    )

    return movies[["movie_id", "title", "tags"]]
