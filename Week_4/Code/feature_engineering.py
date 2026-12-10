import pandas as pd
import numpy as np
import os
from textblob import TextBlob

# ==========================================
# WEEK 4 - FEATURE ENGINEERING
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "Week_3",
    "Output",
    "final_processed_beauty_reviews.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "Week_4",
    "Output"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("=" * 65)
print("       ADVANCED FEATURE ENGINEERING")
print("=" * 65)

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded Successfully!")
print("Original Records:", len(df))

# ==========================================
# 2. REVIEW LENGTH
# ==========================================

print("\n[1] Creating Review Length")

df["review_length"] = (
    df["review_text"]
    .fillna("")
    .astype(str)
    .str.split()
    .str.len()
)

# ==========================================
# 3. TITLE LENGTH
# ==========================================

print("[2] Creating Title Length")

df["title_length"] = (
    df["review_title"]
    .fillna("")
    .astype(str)
    .str.split()
    .str.len()
)

# ==========================================
# 4. RATING CATEGORY
# ==========================================

print("[3] Creating Rating Category")

def categorize_rating(rating):

    if rating >= 4:
        return "Positive"

    elif rating == 3:
        return "Neutral"

    else:
        return "Negative"

df["rating_category"] = df["rating"].apply(
    categorize_rating
)

# ==========================================
# 5. REVIEW SENTIMENT
# ==========================================

print("[4] Creating Review Sentiment")

def analyze_sentiment(text):

    polarity = TextBlob(str(text)).sentiment.polarity

    if polarity > 0:
        return "Positive"

    elif polarity < 0:
        return "Negative"

    else:
        return "Neutral"

df["review_sentiment"] = df["review_text"].apply(
    analyze_sentiment
)

# ==========================================
# 6. CUSTOMER REVIEW COUNT
# ==========================================

print("[5] Creating Customer Review Count")

df["customer_review_count"] = (
    df.groupby("user_id")["user_id"]
    .transform("count")
)

# ==========================================
# 7. REVIEW DATE FEATURES
# ==========================================

print("[6] Creating Date Features")

df["review_date"] = pd.to_datetime(
    df["review_date"],
    errors="coerce",
    utc=True
)

df["review_year"] = df["review_date"].dt.year

df["review_month"] = df["review_date"].dt.month

df["review_day"] = df["review_date"].dt.day

df["review_dayofweek"] = df["review_date"].dt.dayofweek

# ==========================================
# 8. HELPFUL REVIEW
# ==========================================

print("[7] Creating Helpful Review Feature")

df["helpful_review"] = np.where(
    df["helpful_votes"] > 0,
    1,
    0
)

# ==========================================
# 9. VERIFIED STATUS
# ==========================================

print("[8] Creating Verified Status")

df["verified_status"] = df["verified_purchase"].astype(int)

# ==========================================
# 10. REVIEW ENGAGEMENT
# ==========================================

print("[9] Creating Review Engagement")

df["review_engagement"] = (
    df["helpful_votes"] *
    df["review_length"]
)

# ==========================================
# 11. PRODUCT REVIEW COUNT
# ==========================================

print("[10] Creating Product Review Count")

df["product_review_count"] = (
    df.groupby("parent_product_id")["product_id"]
    .transform("count")
)

# ==========================================
# 12. DISPLAY NEW FEATURES
# ==========================================

new_features = [
    "review_length",
    "title_length",
    "rating_category",
    "review_sentiment",
    "customer_review_count",
    "review_year",
    "review_month",
    "review_day",
    "review_dayofweek",
    "helpful_review",
    "verified_status",
    "review_engagement",
    "product_review_count"
]

print("\n[11] NEW FEATURE PREVIEW")

print(df[new_features].head(10).to_string(index=False))

# ==========================================
# 13. FEATURE SUMMARY
# ==========================================

print("\n[12] FEATURE SUMMARY")

print(df[new_features].describe(include="all").to_string())

# ==========================================
# 14. SAVE ENGINEERED DATASET
# ==========================================

OUTPUT_PATH = os.path.join(
    OUTPUT_DIR,
    "engineered_beauty_reviews.csv"
)

df.to_csv(OUTPUT_PATH, index=False)

print("\nEngineered Dataset Saved Successfully!")

print("Output File:", OUTPUT_PATH)

# ==========================================
# COMPLETION
# ==========================================

print("\n" + "=" * 65)

print("FEATURE ENGINEERING COMPLETED SUCCESSFULLY!")

print("Original Columns:", 11)

print("New Features Created:", len(new_features))

print("Total Columns:", len(df.columns))

print("=" * 65)