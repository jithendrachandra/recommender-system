# Featurization and data processing utils
import pandas as pd
from sklearn.preprocessing import LabelEncoder
import numpy as np

def load_and_encode(path):
    df = pd.read_csv(path)
    user_enc = LabelEncoder()
    item_enc = LabelEncoder()
    df['user'] = user_enc.fit_transform(df['userId'])
    df['item'] = item_enc.fit_transform(df['movieId'])
    return df, user_enc, item_enc

def create_user_item_matrix(df):
    n_users = df['user'].nunique()
    n_items = df['item'].nunique()
    mat = np.zeros((n_users, n_items))
    for row in df.itertuples():
        mat[row.user, row.item] = row.rating
    return mat
