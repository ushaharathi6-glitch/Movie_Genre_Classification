
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Get project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Dataset path
DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "cleaned_movies.csv"
)

# Output directory
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATASET_PATH)

print("Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

# Calculate description length
df["description_length"] = (
    df["description"].astype(str).str.split().str.len()
)

# 1. Genre Distribution
genre_counts = df["genre"].value_counts()

plt.figure(figsize=(12, 6))
sns.barplot(
    x=genre_counts.index,
    y=genre_counts.values
)

plt.title("Movie Distribution Across Genres")
plt.xlabel("Movie Genres")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "genre_distribution.png")
)
plt.show()

# 2. Top 10 Movie Genres
top_genres = genre_counts.head(10)

plt.figure(figsize=(10, 6))
sns.barplot(
    x=top_genres.values,
    y=top_genres.index
)

plt.title("Top 10 Movie Genres")
plt.xlabel("Number of Movies")
plt.ylabel("Genre")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "top_10_genres.png")
)
plt.show()

# 3. Movie Description Length Distribution
plt.figure(figsize=(10, 6))
sns.histplot(
    df["description_length"],
    bins=30,
    kde=True
)

plt.title("Distribution of Movie Description Length")
plt.xlabel("Number of Words")
plt.ylabel("Number of Movies")
plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT_DIR, "description_length.png")
)
plt.show()

# 4. Display statistics
print("\nGenre Distribution:")
print(genre_counts)

print("\nDescription Length Statistics:")
print(df["description_length"].describe())

print("\nEDA Completed Successfully!")

print("\nGraphs saved inside outputs folder.")
