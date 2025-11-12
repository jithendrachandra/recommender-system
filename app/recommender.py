# Core ML logic, algorithms, hybrid/ensemble models
import pickle
import numpy as np
from app.config import MODEL_PATH

class Recommender:
    def __init__(self):
        with open(MODEL_PATH, "rb") as f:
            d = pickle.load(f)
        self.model = d['model']
        self.user_enc = d['user_enc']
        self.item_enc = d['item_enc']
        self.df = d['df']

    def recommend_movies(self, user_id, n=5):
        user_idx = self.user_enc.transform([user_id])[0]
        # Find unrated movies by user
        user_row = self.df[self.df['user'] == user_idx]
        watched = set(user_row['item'])
        all_items = set(range(len(self.item_enc.classes_)))
        unwatched = list(all_items - watched)
        user_vector = np.zeros(len(self.item_enc.classes_))
        for row in user_row.itertuples():
            user_vector[row.item] = row.rating
        dists, idxs = self.model.kneighbors([user_vector], n_neighbors=n+len(watched))
        recs = [idx for idx in idxs[0] if idx not in watched]
        return [self.item_enc.inverse_transform([idx])[0] for idx in recs[:n]]
