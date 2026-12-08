
# ==============================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - DATA STANDARDIZATION
# ==============================================

import pandas as pd
import numpy as np
import os

# 1. Load Original Dataset

input_file = "Week_2/Dataset/beauty_reviews.csv"

df = pd.read_csv(input_file)

print("Dataset Loaded Successfully!")
print("Original Shape:", df.shape)

# 2. Check Invalid Ratings

invalid_ratings = df[
    (df["rating"] < 1) |
    (df["rating"] > 5)
]

print("\nInvalid Ratings:", len(invalid_ratings))

# 3. Check Negative Helpful Votes

negative_votes = df[
    df["helpful_votes"] < 0
]

print("Negative Helpful Votes:", len(negative_votes))

# 4. Remove Extra Spaces

text_columns = [
    "product_id",
    "parent_product_id",
    "user_id",
    "review_title",
    "review_text"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

# 5. Standardize Review Title

df["review_title"] = df["review_title"].str.replace(
    r"\s+", " ", regex=True
)

# 6. Standardize Review Text

df["review_text"] = df["review_text"].str.replace(
    r"\s+", " ", regex=True
)

# 7. Convert Unix Timestamp Milliseconds to Date

df["review_date"] = pd.to_datetime(
    df["review_date"],
    unit="ms",
    errors="coerce",
    utc=True
)

print("\nReview Date Conversion Completed!")

# 8. Standardize Verified Purchase

df["verified_purchase"] = (
    df["verified_purchase"]
    .astype("string")
    .str.strip()
    .str.lower()
    .map({
        "true": True,
        "false": False
    })
)

# 9. Check Missing Values

print("\nMissing Values:")
print(df.isnull().sum())

# 10. Check Date Range

print("\nReview Date Range:")
print("Minimum:", df["review_date"].min())
print("Maximum:", df["review_date"].max())

# 11. Save Standardized Dataset

output_file = (
    "Week_3/Output/standardized_beauty_reviews.csv"
)

os.makedirs("Week_3/Output", exist_ok=True)

df.to_csv(output_file, index=False)

# 12. Save Standardization Report

os.makedirs("Week_3/Reports", exist_ok=True)

with open(
    "Week_3/Reports/standardization_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("DATA STANDARDIZATION REPORT\n")
    file.write("=" * 40 + "\n\n")

    file.write(f"Total Records: {len(df)}\n")
    file.write(f"Invalid Ratings: {len(invalid_ratings)}\n")
    file.write(f"Negative Helpful Votes: {len(negative_votes)}\n")

    file.write("\nMissing Values:\n")
    file.write(df.isnull().sum().to_string())

    file.write("\n\nDate Range:\n")
    file.write(str(df["review_date"].min()))
    file.write(" to ")
    file.write(str(df["review_date"].max()))

print("\n================================")
print("STANDARDIZATION COMPLETED!")
print("================================")

print("Final Shape:", df.shape)
print("Saved:", output_file)
