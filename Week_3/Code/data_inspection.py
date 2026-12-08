
# ==========================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - DATA INSPECTION
# ==========================================

import pandas as pd
import numpy as np
import os

# Dataset Path
file_path = "Week_2/Dataset/beauty_reviews.csv"

# Check whether file exists
if not os.path.exists(file_path):
    print("Error: Dataset file not found!")
    exit()

# Load Dataset
df = pd.read_csv(file_path)

print("\n========== DATASET OVERVIEW ==========")

# 1. Dataset Shape
print("\n1. Dataset Shape:")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. Column Names
print("\n2. Column Names:")
print(df.columns.tolist())

# 3. Dataset Information
print("\n3. Dataset Information:")
df.info()

# 4. First Five Records
print("\n4. First Five Records:")
print(df.head())

# 5. Missing Values
print("\n5. Missing Values:")
print(df.isnull().sum())

# 6. Duplicate Records
print("\n6. Duplicate Records:")
print("Total Duplicates:", df.duplicated().sum())

# 7. Statistical Summary
print("\n7. Statistical Summary:")
print(df.describe(include="all"))

# 8. Data Types
print("\n8. Data Types:")
print(df.dtypes)

# Save Inspection Report
os.makedirs("Week_3/Reports", exist_ok=True)

with open("Week_3/Reports/data_inspection_report.txt", "w",
          encoding="utf-8") as file:

    file.write("BEAUTY PRODUCT ANALYSIS - DATA INSPECTION REPORT\n")
    file.write("=" * 55 + "\n\n")

    file.write(f"Total Rows: {df.shape[0]}\n")
    file.write(f"Total Columns: {df.shape[1]}\n\n")

    file.write("COLUMN NAMES:\n")
    file.write(str(df.columns.tolist()) + "\n\n")

    file.write("MISSING VALUES:\n")
    file.write(df.isnull().sum().to_string() + "\n\n")

    file.write(f"Duplicate Records: {df.duplicated().sum()}\n\n")

    file.write("DATA TYPES:\n")
    file.write(df.dtypes.to_string() + "\n\n")

    file.write("STATISTICAL SUMMARY:\n")
    file.write(df.describe(include="all").to_string())

print("\nInspection completed successfully!")
print("Report saved in Week_3/Reports/")
