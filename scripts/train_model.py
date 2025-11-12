import pickle
from app.feature_engineering import load_and_encode, create_user_item_matrix
from sklearn.neighbors import NearestNeighbors

df, user_enc, item_enc = load_and_encode("data/processed/ratings.csv")
matrix = create_user_item_matrix(df)

model = NearestNeighbors(metric="cosine", algorithm="brute")
model.fit(matrix)

with open("models/trained_model.pkl", "wb") as f:
    pickle.dump({
        "model": model,
        "user_enc": user_enc,
        "item_enc": item_enc,
        "df": df
    }, f)
