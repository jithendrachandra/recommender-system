from app.recommender import Recommender

def test_recommend():
    rec = Recommender()
    recs = rec.recommend_movies(1, n=3)
    assert isinstance(recs, list)
    assert len(recs) <= 3
