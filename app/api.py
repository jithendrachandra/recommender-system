# FastAPI/Flask backend (serves recommendations)
from fastapi import FastAPI, Query
from app.recommender import Recommender

app = FastAPI()
rec = Recommender()

@app.get("/recommend")
def recommend(user_id: int, n: int = 5):
    recs = rec.recommend_movies(user_id, n)
    return {"user_id": user_id, "recommendations": recs}
