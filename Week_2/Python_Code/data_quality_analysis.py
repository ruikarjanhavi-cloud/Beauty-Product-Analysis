import pandas as pd
import os

print("=" * 60)
print("BEAUTY PRODUCT DATA - QUALITY ASSESSMENT")
print("=" * 60)

# Load Dataset
file_path = "Dataset/beauty_reviews.csv"

df = pd.read_csv(file_path)

# 1. Total Records
print("\n1. TOTAL RECORDS")
print("-" * 40)

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. Missing Values
print("\n2. MISSING VALUES")
print("-" * 40)

missing_values = df.isnull().sum()

print(missing_values)

# 3. Duplicate Records
print("\n3. DUPLICATE RECORDS")
print("-" * 40)

duplicates = df.duplicated().sum()

print("Total Duplicate Records:", duplicates)

# 4. Incorrect Ratings
print("\n4. RATING VALIDATION")
print("-" * 40)

print("Rating Data Type:", df["rating"].dtype)

invalid_ratings = df[
    (df["rating"] < 1) | (df["rating"] > 5)
]

print("Invalid Ratings:", len(invalid_ratings))

print("Available Rating Values:")
print(sorted(df["rating"].dropna().unique()))

# 5. Empty Reviews
print("\n5. EMPTY REVIEW TEXT")
print("-" * 40)

empty_reviews = df["review_text"].isna().sum()

print("Empty Reviews:", empty_reviews)

# 6. Data Types
print("\n6. DATA TYPES")
print("-" * 40)

print(df.dtypes)

# 7. Statistical Summary
print("\n7. STATISTICAL SUMMARY")
print("-" * 40)

print(df.describe(include="all"))

# 8. Missing Value Percentage
print("\n8. MISSING VALUE PERCENTAGE")
print("-" * 40)

missing_percentage = (
    df.isnull().sum() / len(df)
) * 100

print(missing_percentage.round(2))

# 9. Save Quality Report
report_path = "Analysis_Results/data_quality_report.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("BEAUTY PRODUCT DATA QUALITY REPORT\n")
    file.write("=" * 50 + "\n\n")

    file.write(f"Total Records: {df.shape[0]}\n")
    file.write(f"Total Columns: {df.shape[1]}\n\n")

    file.write("Missing Values:\n")
    file.write(missing_values.to_string())

    file.write("\n\nDuplicate Records:\n")
    file.write(str(duplicates))

    file.write("\n\nInvalid Ratings:\n")
    file.write(str(len(invalid_ratings)))

    file.write("\n\nData Types:\n")
    file.write(df.dtypes.to_string())

    file.write("\n\nMissing Value Percentage:\n")
    file.write(missing_percentage.round(2).to_string())

print("\n" + "=" * 60)
print("DATA QUALITY ANALYSIS COMPLETED!")
print("Report Saved:", report_path)
print("=" * 60)