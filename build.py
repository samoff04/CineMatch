import pickle
import pandas as pd
import os

from ml.preprocess import preprocess
from ml.model import train_model

print("Loading data...")

movies = pd.read_csv("data/tmdb_5000_movies.csv")
credits = pd.read_csv("data/tmdb_5000_credits.csv")

movies = movies.merge(credits, on="title")

print("Preprocessing...")

movies = preprocess(movies)

movies = movies[[
    "movie_id",
    "title",
    "tags",
    "vote_average",
    "vote_count"
]]

print("Training model...")

similarity = train_model(movies)

os.makedirs("artifacts", exist_ok=True)

pickle.dump(movies, open("artifacts/movies.pkl", "wb"))
pickle.dump(similarity, open("artifacts/similarity.pkl", "wb"))

print("DONE")