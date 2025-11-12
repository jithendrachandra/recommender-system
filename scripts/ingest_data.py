import pandas as pd
import os
import zipfile
import requests

def download_and_extract(url, extract_to):
    r = requests.get(url)
    os.makedirs(extract_to, exist_ok=True)
    zip_path = os.path.join(extract_to, "ml.zip")
    with open(zip_path, "wb") as f:
        f.write(r.content)
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    os.remove(zip_path)

def main():
    url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
    extract_to = "data/raw/"
    download_and_extract(url, extract_to)
    df = pd.read_csv("data/raw/ml-latest-small/ratings.csv")
    os.makedirs("data/processed/", exist_ok=True)
    df.to_csv("data/processed/ratings.csv", index=False)

if __name__ == "__main__":
    main()
