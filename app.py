import streamlit as st
import requests
from src.omdb import get_movie_info

st.set_page_config(page_title="CineMatch", layout="wide")

API_URL = "http://127.0.0.1:8000"

st.title("🎬 CineMatch")

movie = st.text_input("Enter Movie Name")

if st.button("Recommend"):

    try:
        res = requests.get(f"{API_URL}/recommend/{movie}")

        data = res.json()["recommendations"]

        if len(data) == 0:
            st.error("Movie not found. Try correct name from dataset.")
        else:
            st.success("Top Recommendations:")

            cols = st.columns(len(data))

            for i, col in enumerate(cols):
                with col:

                    info = get_movie_info(data[i]["title"])

                    st.subheader(data[i]["title"])

                    st.image(info["poster"], use_container_width=True)

                    st.write(f"⭐ TMDB Rating: {data[i]['rating']}")
                    st.write(f"🎬 Year: {info['year']}")
                    st.write(f"🔥 Votes: {data[i]['votes']}")

    except:
        st.error("Backend not running. Start FastAPI first.")