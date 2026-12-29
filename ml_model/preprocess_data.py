
import os
import re
import pandas as pd

# Get project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Dataset paths
DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "train_data.txt"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR, "dataset", "cleaned_movies.csv"
)

# Column names
columns = ["movie_id", "title", "genre", "description"]

# Load dataset
df = pd.read_csv(
    DATASET_PATH,
    sep=" ::: ",
    engine="python",
    names=columns,
    header=None,
    encoding="utf-8"
)

print("Original Dataset Shape:", df.shape)

# 1. Remove leading and trailing spaces
for column in ["title", "genre", "description"]:
    df[column] = df[column].astype("string").str.strip()

# 2. Replace empty strings with missing values
df.replace(r"^\s*$", pd.NA, regex=True, inplace=True)

# 3. Remove records with missing essential values
df.dropna(
    subset=["title", "genre", "description"],
    inplace=True
)

# 4. Remove duplicate records
df.drop_duplicates(inplace=True)

# 5. Clean movie descriptions
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["description"] = df["description"].apply(clean_text)

# 6. Reset index
df.reset_index(drop=True, inplace=True)

# 7. Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

# Display results
print("\nData Cleaning Completed!")

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nGenre Distribution:")
print(df["genre"].value_counts())

print("\nCleaned Dataset Saved At:")
print(OUTPUT_PATH)
