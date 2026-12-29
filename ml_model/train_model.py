
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

import matplotlib.pyplot as plt
import seaborn as sns

# 1. Project paths
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "cleaned_movies.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "ml_model")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# 2. Load cleaned dataset
df = pd.read_csv(DATASET_PATH)

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# Remove any remaining missing records
df.dropna(subset=["description", "genre"], inplace=True)

X = df["description"].astype(str)
y = df["genre"].astype(str)

# 3. Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# 4. Convert text into numerical features
tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=50000,
    ngram_range=(1, 2),
    min_df=2,
    sublinear_tf=True
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("\nTF-IDF Transformation Completed!")
print("Training Feature Shape:", X_train_tfidf.shape)

# 5. Create Logistic Regression model
model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
)

# 6. Train model
print("\nTraining Machine Learning Model...")

model.fit(X_train_tfidf, y_train)

print("Model Training Completed!")

# 7. Make predictions
y_pred = model.predict(X_test_tfidf)

# 8. Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# 9. Generate confusion matrix
cm = confusion_matrix(
    y_test,
    y_pred,
    labels=model.classes_
)

plt.figure(figsize=(15, 12))

sns.heatmap(
    cm,
    cmap="Blues",
    xticklabels=model.classes_,
    yticklabels=model.classes_
)

plt.title("Movie Genre Classification - Confusion Matrix")
plt.xlabel("Predicted Genre")
plt.ylabel("Actual Genre")
plt.xticks(rotation=90)
plt.yticks(rotation=0)
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "confusion_matrix.png")
)

plt.close()

# 10. Save trained model and vectorizer
joblib.dump(
    model,
    os.path.join(MODEL_DIR, "genre_model.pkl")
)

joblib.dump(
    tfidf,
    os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")
)

print("\nModel and Vectorizer Saved Successfully!")

print("\nML Training Process Completed!")
