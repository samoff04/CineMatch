import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OMDB_API_KEY")

def get_movie_info(title):
    try:
        url = f"http://www.omdbapi.com/?t={title}&apikey={API_KEY}"
        data = requests.get(url, timeout=5).json()

        poster = data.get("Poster", "")

        if not poster or poster == "N/A":
            poster = "https://dummyimage.com/300x450/000/fff&text=No+Poster"

        return {
            "poster": poster,
            "rating": data.get("imdbRating", "N/A"),
            "year": data.get("Year", "N/A")
        }

    except:
        return {
            "poster": "https://dummyimage.com/300x450/000/fff&text=No+Poster",
            "rating": "N/A",
            "year": "N/A"
        }