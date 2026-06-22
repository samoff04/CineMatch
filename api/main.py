from fastapi import FastAPI
import pickle

app = FastAPI()

movies = pickle.load(open("artifacts/movies.pkl", "rb"))
similarity = pickle.load(open("artifacts/similarity.pkl", "rb"))

def recommend(movie):
    movie = movie.lower().strip()

    match = movies[movies["title"].str.lower() == movie]

    if match.empty:
        return []

    idx = match.index[0]

    distances = sorted(
        list(enumerate(similarity[idx])),
        reverse=True,
        key=lambda x: x[1]
    )

    results = []

    for i in distances[1:6]:
        results.append({
            "title": movies.iloc[i[0]]["title"],
            "rating": float(movies.iloc[i[0]]["vote_average"]),
            "votes": int(movies.iloc[i[0]]["vote_count"])
        })

    return results


@app.get("/")
def home():
    return {"status": "CineMatch API running"}

@app.get("/recommend/{movie}")
def get_recommend(movie: str):
    return {
        "movie": movie,
        "recommendations": recommend(movie)
    }