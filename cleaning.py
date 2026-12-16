import pandas as pd

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

# Display first 5 rows
print(df.head())

# Dataset information
print("\nDataset Size:", df.shape)
print("\nColumns:", df.columns.tolist())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing values

df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['date_added'] = df['date_added'].fillna('Unknown')
df['rating'] = df['rating'].fillna(df['rating'].mode()[0])
df['duration'] = df['duration'].fillna('Unknown')
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print("Dataset Size After Removing Duplicates:", df.shape)
df.to_csv("output/netflix_cleaned.csv", index=False)
print("\nCleaned dataset saved successfully!")
# Cleaning Summary
print("\n--- DATA CLEANING SUMMARY ---")
print("Final Dataset Shape:", df.shape)
print("Total Missing Values:", df.isnull().sum().sum())
print("Total Duplicate Records:", df.duplicated().sum())