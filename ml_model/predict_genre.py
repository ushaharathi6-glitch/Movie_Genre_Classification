
import os
import joblib

# Get project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Model paths
MODEL_PATH = os.path.join(
    BASE_DIR, "ml_model", "genre_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    BASE_DIR, "ml_model", "tfidf_vectorizer.pkl"
)

# Check model files
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Trained model not found. Run train_model.py first.")

if not os.path.exists(VECTORIZER_PATH):
    raise FileNotFoundError("TF-IDF vectorizer not found. Run train_model.py first.")

# Load trained model and vectorizer
model = joblib.load(MODEL_PATH)
tfidf = joblib.load(VECTORIZER_PATH)

print("Movie Genre Classification System")
print("----------------------------------")

while True:

    description = input(
        "\nEnter Movie Description (or type exit): "
    )

    if description.lower().strip() == "exit":
        print("Thank you!")
        break

    if not description.strip():
        print("Please enter a valid description.")
        continue

    # Convert description into numerical features
    description_vector = tfidf.transform([description])

    # Predict genre
    prediction = model.predict(description_vector)[0]

    # Calculate prediction confidence
    probabilities = model.predict_proba(description_vector)[0]
    confidence = max(probabilities) * 100

    print("\nPredicted Movie Genre:", prediction)
    print("Prediction Confidence:", round(confidence, 2), "%")
