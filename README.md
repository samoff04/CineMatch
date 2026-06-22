# CineMatch (ML + FastAPI + Streamlit)

A production-style movie recommendation system built using Machine Learning (TF-IDF + Cosine Similarity), FastAPI backend, and Streamlit frontend. The system uses the TMDB dataset for training and OMDb API for fetching movie posters, ratings, and metadata.

---

## Features

- Content-based recommendation system using TF-IDF + Cosine Similarity  
- FastAPI backend for serving recommendations via REST API  
- Streamlit frontend for interactive user interface  
- OMDb API integration for posters, ratings, and year  
- Secure API key management using `.env`  
- Modular and production-style project structure  
- Clean separation of ML, backend, and frontend layers  
- Scalable and extendable architecture  

---

## Tech Stack

Python, Pandas, NumPy, Scikit-learn, FastAPI, Streamlit, Requests, python-dotenv

---

## Download dataset from Kaggle:
https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

---

## Project Structure
```
movie-recommender/  
├── data/ (tmdb_5000_movies.csv, tmdb_5000_credits.csv)  
├── artifacts/ (movies.pkl, similarity.pkl)  
├── ml/ (preprocess.py, model.py, train.py)  
├── api/ (main.py)  
├── src/ (omdb.py)  
├── app.py  
├── build.py  
├── requirements.txt  
├── images/ (image.png, image-1.png)
├── .gitignore  
├── .env.example  
```
---

## Overview

![alt text](images/image.png)
![alt text](images/image-1.png)

---

## Installation
```
pip install -r requirements.txt  
```
## Environment Setup
```
Create a `.env` file in root directory:  
OMDB_API_KEY=your_api_key_here  
```
## Training the Model
```
python build.py  
```
This will generate:
```
movies.pkl  
similarity.pkl  
```
inside artifacts folder.

## Running Backend (FastAPI)
```
uvicorn api.main:app --reload  
```
Backend runs at:
```
http://127.0.0.1:8000  
```
API docs:
```
http://127.0.0.1:8000/docs  
```
## Running Frontend (Streamlit)
```
streamlit run app.py  
```
---

## How It Works

- TMDB dataset is loaded and merged (movies + credits).  
- Genres, cast, crew, and keywords are extracted and cleaned.  
- A combined text representation (“tags”) is created for each movie.  
- TF-IDF converts text into vectors.  
- Cosine similarity computes similarity between all movies.  
- User inputs a movie name.  
- Backend returns top similar movies.  
- OMDb API fetches poster, rating, and year.  
- Streamlit displays results in UI.  

---

## API Endpoints

GET / → API status  
GET /recommend/{movie} → returns top 5 similar movies  

---

## Future Improvements

- Collaborative filtering (Netflix-style recommendations)  
- Deep learning embeddings (BERT / Transformers)  
- Hybrid recommendation system (content + popularity + ratings)  
- Docker containerization  
- Cloud deployment (AWS / Render)  
- Real-time caching using Redis  
- Advanced search with autocomplete  
- Netflix-style UI using React  
- User authentication system  
- Logging and monitoring for production use

---

## Author

Samarth Varshney
