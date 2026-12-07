import pandas as pd
import os

print("=" * 50)
print("BEAUTY PRODUCT DATA CLEANING")
print("=" * 50)

# Load original dataset
input_file = "Dataset/beauty_reviews.csv"

df = pd.read_csv(input_file)

# Original dataset count
original_rows = len(df)

print("\nOriginal Records:", original_rows)

# 1. Remove duplicate records
df = df.drop_duplicates()

print("After Removing Duplicates:", len(df))

# 2. Remove rows with missing review text
df = df.dropna(subset=["review_text"])

print("After Removing Missing Reviews:", len(df))

# 3. Remove empty review text
df["review_text"] = df["review_text"].astype(str).str.strip()

df = df[df["review_text"] != ""]

print("After Removing Empty Reviews:", len(df))

# 4. Clean review title
df["review_title"] = df["review_title"].fillna("No Title")

# 5. Convert review text to lowercase
df["review_text"] = df["review_text"].str.lower()

# 6. Clean extra spaces
df["review_text"] = df["review_text"].str.replace(
    r"\s+", " ", regex=True
).str.strip()

# 7. Validate ratings
df = df[df["rating"].between(1, 5)]

# 8. Save cleaned dataset
output_file = "Dataset/cleaned_beauty_reviews.csv"

df.to_csv(output_file, index=False)

# 9. Cleaning summary
removed_rows = original_rows - len(df)

print("\n" + "=" * 50)
print("DATA CLEANING SUMMARY")
print("=" * 50)

print("Original Records:", original_rows)
print("Final Records:", len(df))
print("Removed Records:", removed_rows)
print("Remaining Duplicates:", df.duplicated().sum())
print("Missing Review Text:", df["review_text"].isnull().sum())

print("\nCleaned Dataset Saved Successfully!")
print("File:", output_file)

print("\nDATA CLEANING COMPLETED!")