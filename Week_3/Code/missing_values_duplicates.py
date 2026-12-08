
# ==============================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - MISSING VALUES & DUPLICATES
# ==============================================

import pandas as pd
import os

# 1. Load Original Dataset

input_file = "Week_2/Dataset/beauty_reviews.csv"

df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# 2. Check Missing Values Before Cleaning

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# 3. Handle Missing Values

df["review_title"] = df["review_title"].fillna("No Title")

df["review_text"] = df["review_text"].fillna(
    "No Review Provided"
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 4. Check Duplicate Records

duplicates = df.duplicated().sum()

print("\nDuplicate Records Found:", duplicates)

# 5. Remove Duplicate Records

df = df.drop_duplicates()

print("Duplicates After Removal:", df.duplicated().sum())

# 6. Final Dataset Information

print("\nFinal Dataset Shape:", df.shape)

# 7. Save Cleaned Dataset

output_folder = "Week_3/Output"

os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder,
    "cleaned_beauty_reviews.csv"
)

df.to_csv(output_file, index=False)

# 8. Save Cleaning Report

report_file = "Week_3/Reports/cleaning_report.txt"

with open(report_file, "w", encoding="utf-8") as file:

    file.write("BEAUTY PRODUCT ANALYSIS\n")
    file.write("DATA CLEANING REPORT\n")
    file.write("=" * 40 + "\n\n")

    file.write(f"Original Records: 20000\n")
    file.write(f"Records After Cleaning: {len(df)}\n")
    file.write(f"Duplicates Removed: {duplicates}\n\n")

    file.write("Missing Values After Cleaning:\n")
    file.write(df.isnull().sum().to_string())

    file.write("\n\nCleaning completed successfully!")

print("\n================================")
print("DATA CLEANING COMPLETED!")
print("================================")

print("Cleaned Dataset:", output_file)
print("Cleaning Report:", report_file)
