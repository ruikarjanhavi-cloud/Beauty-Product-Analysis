# ==========================================================
# WEEK 5 - FEATURE ENGINEERING
# BEAUTY PRODUCT ANALYSIS
# ==========================================================

import pandas as pd
import os

print("=" * 55)
print("       FEATURE ENGINEERING")
print("=" * 55)

# STEP 1: Load Dataset

df = pd.read_csv(
    "Week_3/Output/final_processed_beauty_reviews.csv"
)

print("\nDataset Loaded Successfully!")
print("Original Records:", len(df))


# STEP 2: Create Review Length

df["review_length"] = df["review_text"].astype(str).apply(len)


# STEP 3: Create Title Length

df["title_length"] = df["review_title"].astype(str).apply(len)


# STEP 4: Convert Review Date

df["review_date"] = pd.to_datetime(
    df["review_date"],
    errors="coerce"
)


# STEP 5: Extract Month

df["review_month"] = df["review_date"].dt.month


# STEP 6: Extract Day of Week

df["review_dayofweek"] = df["review_date"].dt.dayofweek


# STEP 7: Select Machine Learning Features

features = [
    "review_length",
    "title_length",
    "helpful_votes",
    "verified_purchase",
    "review_month",
    "review_dayofweek"
]

target = "rating"


# STEP 8: Display Features

print("\nSelected Input Features:")
print(features)

print("\nTarget Variable:")
print(target)


# STEP 9: Save Prepared Dataset

os.makedirs("Week_5/Results", exist_ok=True)

df.to_csv(
    "Week_5/Results/beauty_modeling_dataset.csv",
    index=False
)

print("\nNew Features Created Successfully!")

print("\nFinal Dataset Shape:", df.shape)

print("\nFeature Engineering Completed!")