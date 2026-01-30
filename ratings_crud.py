from sqlalchemy.orm import Session
from database import Rating

def add_rating(db: Session, user_id: str, movie: str, rating: int):
    db.add(Rating(user_id=user_id, movie=movie, rating=rating))
    db.commit()

def update_rating(db: Session, user_id: str, movie: str, rating: int):
    r = db.query(Rating).filter_by(user_id=user_id, movie=movie).first()
    if not r:
        raise ValueError("Rating not found")
    r.rating = rating
    db.commit()

def delete_rating(db: Session, user_id: str, movie: str):
    r = db.query(Rating).filter_by(user_id=user_id, movie=movie).first()
    if r:
        db.delete(r)
        db.commit()

def get_user_ratings(db: Session, user_id: str):
    return db.query(Rating).filter_by(user_id=user_id).all()