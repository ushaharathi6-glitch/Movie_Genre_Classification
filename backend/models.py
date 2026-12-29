
import os
import joblib

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

MODEL_PATH = os.path.join(
    BASE_DIR, "ml_model", "genre_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    BASE_DIR, "ml_model", "tfidf_vectorizer.pkl"
)

# Load trained model
model = joblib.load(MODEL_PATH)

# Load TF-IDF vectorizer
tfidf = joblib.load(VECTORIZER_PATH)


def predict_movie_genre(description):

    # Convert text into numerical features
    description_vector = tfidf.transform([description])

    # Predict genre
    prediction = model.predict(description_vector)[0]

    # Calculate confidence
    probabilities = model.predict_proba(description_vector)[0]

    confidence = max(probabilities) * 100

    return prediction, round(float(confidence), 2)
