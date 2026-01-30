import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.title("🎬 Hybrid Movie Recommender")

user_id = st.text_input("User ID", "user_001")

movies = requests.get(f"{API}/movies").json()
movie = st.selectbox("Select Movie", movies)

rating = st.slider("Rate", 1, 5, 3)

if st.button("Add / Update Rating"):
    requests.post(f"{API}/rate", params={
        "user_id": user_id,
        "movie": movie,
        "rating": rating
    })
    st.success("Saved")

if st.button("Delete Rating"):
    requests.delete(f"{API}/rate", params={
        "user_id": user_id,
        "movie": movie
    })

st.divider()

if st.button("Recommend"):
    recs = requests.get(
        f"{API}/recommend",
        params={"movie": movie, "user_id": user_id}
    ).json()

    for r in recs:
        st.write("🎬", r["title"])