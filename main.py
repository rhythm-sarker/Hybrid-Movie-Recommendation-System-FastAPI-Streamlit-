from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from data_loader import load_and_process_data
from recommender import initialize_recommender, hybrid_recommend
from database import SessionLocal
from ratings_crud import add_rating, update_rating, delete_rating, get_user_ratings

app = FastAPI(title="Hybrid Movie Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

movies_df = load_and_process_data()
initialize_recommender(movies_df)

@app.get("/movies")
def movies():
    return movies_df["title"].tolist()

@app.post("/rate")
def rate(user_id: str, movie: str, rating: int, db: Session = Depends(get_db)):
    add_rating(db, user_id, movie, rating)
    return {"message": "Rating added"}

@app.put("/rate")
def update(user_id: str, movie: str, rating: int, db: Session = Depends(get_db)):
    try:
        update_rating(db, user_id, movie, rating)
        return {"message": "Rating updated"}
    except ValueError:
        raise HTTPException(status_code=404, detail="Rating not found")

@app.delete("/rate")
def delete(user_id: str, movie: str, db: Session = Depends(get_db)):
    delete_rating(db, user_id, movie)
    return {"message": "Rating deleted"}

@app.get("/recommend")
def recommend(movie: str, user_id: str, db: Session = Depends(get_db)):
    ratings = get_user_ratings(db, user_id)
    user_ratings = {r.movie: r.rating for r in ratings}

    return hybrid_recommend(movie, user_ratings)