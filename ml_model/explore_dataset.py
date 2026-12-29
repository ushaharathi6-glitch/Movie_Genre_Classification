
import os
import pandas as pd

# Get project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset file path
DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "train_data.txt"
)

# Define column names
columns = ["movie_id", "title", "genre", "description"]

# Load dataset
df = pd.read_csv(
    DATASET_PATH,
    sep=" ::: ",
    engine="python",
    names=columns,
    header=None
)

# Display first 5 records
print("\nFirst 5 Movie Records:")
print(df.head())

# Display dataset shape
print("\nDataset Shape:")
print(df.shape)

# Display missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display available genres
print("\nUnique Genres:")
print(df["genre"].unique())

print("\nGenre Counts:")
print(df["genre"].value_counts())
