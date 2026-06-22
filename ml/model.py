from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def train_model(df):
    tfidf = TfidfVectorizer(max_features=7000, stop_words="english")
    vectors = tfidf.fit_transform(df["tags"])
    return cosine_similarity(vectors)