
# ==================================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - AUTOMATED DATA PREPROCESSING PIPELINE
# ==================================================

import pandas as pd
import numpy as np
import os

from sklearn.preprocessing import MinMaxScaler

# ------------------------------------------
# STEP 1: LOAD RAW DATASET
# ------------------------------------------

input_file = "Week_2/Dataset/beauty_reviews.csv"

output_folder = "Week_3/Output"
report_folder = "Week_3/Reports"

os.makedirs(output_folder, exist_ok=True)
os.makedirs(report_folder, exist_ok=True)

df = pd.read_csv(input_file)

original_rows = len(df)

print("\nSTEP 1: DATA LOADED")
print("Original Shape:", df.shape)


# ------------------------------------------
# STEP 2: HANDLE MISSING VALUES
# ------------------------------------------

df["review_title"] = df["review_title"].fillna("No Title")

df["review_text"] = df["review_text"].fillna(
    "No Review Provided"
)

print("\nSTEP 2: MISSING VALUES HANDLED")


# ------------------------------------------
# STEP 3: REMOVE DUPLICATES
# ------------------------------------------

duplicates_removed = int(df.duplicated().sum())

df = df.drop_duplicates().copy()

print("\nSTEP 3: DUPLICATES REMOVED")
print("Duplicates Removed:", duplicates_removed)


# ------------------------------------------
# STEP 4: DATA STANDARDIZATION
# ------------------------------------------

text_columns = [
    "product_id",
    "parent_product_id",
    "user_id",
    "review_title",
    "review_text"
]

for column in text_columns:
    df[column] = df[column].astype("string").str.strip()

df["review_title"] = df["review_title"].str.replace(
    r"\s+", " ", regex=True
)

df["review_text"] = df["review_text"].str.replace(
    r"\s+", " ", regex=True
)
# Handle missing and empty text values after standardization

df["review_title"] = (
    df["review_title"]
    .replace("", pd.NA)
    .fillna("No Title")
)

df["review_text"] = (
    df["review_text"]
    .replace("", pd.NA)
    .fillna("No Review Provided")
)

df["review_date"] = pd.to_datetime(
    df["review_date"],
    unit="ms",
    errors="coerce",
    utc=True
)

print("\nSTEP 4: DATA STANDARDIZED")


# ------------------------------------------
# STEP 5: DATA VALIDATION
# ------------------------------------------

invalid_ratings = (
    (df["rating"] < 1) |
    (df["rating"] > 5)
)

negative_votes = df["helpful_votes"] < 0

invalid_count = int(invalid_ratings.sum())
negative_count = int(negative_votes.sum())

print("\nSTEP 5: DATA VALIDATION")
print("Invalid Ratings:", invalid_count)
print("Negative Helpful Votes:", negative_count)

# Remove records with invalid numerical values
df = df.loc[
    ~(invalid_ratings | negative_votes)
].copy()


# ------------------------------------------
# STEP 6: VERIFIED PURCHASE STANDARDIZATION
# ------------------------------------------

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

# ------------------------------------------
# STEP 7: OUTLIER DETECTION
# ------------------------------------------

Q1 = df["helpful_votes"].quantile(0.25)
Q3 = df["helpful_votes"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["helpful_votes"] < lower_limit) |
    (df["helpful_votes"] > upper_limit)
]

outlier_count = len(outliers)

print("\nSTEP 7: OUTLIER DETECTION")
print("Helpful Votes Outliers:", outlier_count)

outliers.to_csv(
    f"{output_folder}/detected_outliers.csv",
    index=False
)

# ------------------------------------------
# STEP 8: DATA NORMALIZATION
# ------------------------------------------

scaler = MinMaxScaler()

numerical_columns = [
    "rating",
    "helpful_votes"
]

normalized_values = scaler.fit_transform(
    df[numerical_columns]
)

df["rating_normalized"] = normalized_values[:, 0]

df["helpful_votes_normalized"] = normalized_values[:, 1]

print("\nSTEP 8: NORMALIZATION COMPLETED")


# ------------------------------------------
# STEP 9: SAVE FINAL DATASET
# ------------------------------------------

final_file = (
    f"{output_folder}/final_processed_beauty_reviews.csv"
)

df.to_csv(final_file, index=False)


# ------------------------------------------
# STEP 10: GENERATE PIPELINE REPORT
# ------------------------------------------

report_file = (
    f"{report_folder}/pipeline_execution_report.txt"
)

with open(report_file, "w", encoding="utf-8") as file:

    file.write("BEAUTY PRODUCT ANALYSIS\n")
    file.write("AUTOMATED PREPROCESSING PIPELINE REPORT\n")
    file.write("=" * 50 + "\n\n")

    file.write(f"Original Records: {original_rows}\n")
    file.write(f"Final Records: {len(df)}\n")

    file.write(
        f"Duplicates Removed: {duplicates_removed}\n"
    )

    file.write(
        f"Invalid Ratings: {invalid_count}\n"
    )

    file.write(
        f"Negative Helpful Votes: {negative_count}\n"
    )

    file.write(
        f"Helpful Votes Outliers: {outlier_count}\n"
    )

    file.write(
        f"Final Columns: {len(df.columns)}\n"
    )

    file.write("\nMissing Values:\n")
    file.write(df.isnull().sum().to_string())

    file.write("\n\nFinal Dataset Information:\n")
    file.write(str(df.shape))

    file.write("\n\nPipeline Executed Successfully!")


# ------------------------------------------
# FINAL OUTPUT
# ------------------------------------------

print("\n==========================================")
print("AUTOMATED PIPELINE COMPLETED SUCCESSFULLY!")
print("==========================================")

print("Original Records:", original_rows)
print("Final Records:", len(df))
print("Final Columns:", len(df.columns))

print("\nFinal Dataset:", final_file)
print("Pipeline Report:", report_file)
