import pandas as pd
import numpy as np
import os

# ==========================================
# WEEK 4 - EXPLORATORY DATA ANALYSIS
# ==========================================

# Project Base Directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Dataset Path
DATA_PATH = os.path.join(
    BASE_DIR,
    "Week_3",
    "Output",
    "final_processed_beauty_reviews.csv"
)

print("=" * 65)
print("       WEEK 4 - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

# ==========================================
# 1. LOAD DATASET
# ==========================================

print("\n[1] LOADING DATASET")

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully!")

# ==========================================
# 2. DATASET SHAPE
# ==========================================

print("\n[2] DATASET DIMENSIONS")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# ==========================================
# 3. FIRST FIVE RECORDS
# ==========================================

print("\n[3] FIRST FIVE RECORDS")

print(df.head())

# ==========================================
# 4. COLUMN INFORMATION
# ==========================================

print("\n[4] DATASET INFORMATION")

df.info()

# ==========================================
# 5. COLUMN NAMES
# ==========================================

print("\n[5] COLUMN NAMES")

for column in df.columns:
    print("-", column)

# ==========================================
# 6. DATA TYPES
# ==========================================

print("\n[6] DATA TYPES")

print(df.dtypes)

# ==========================================
# 7. MISSING VALUES
# ==========================================

print("\n[7] MISSING VALUES")

print(df.isnull().sum())

# ==========================================
# 8. DUPLICATE RECORDS
# ==========================================

print("\n[8] DUPLICATE RECORDS")

print("Total Duplicates:", df.duplicated().sum())

# ==========================================
# 9. STATISTICAL SUMMARY
# ==========================================

print("\n[9] STATISTICAL SUMMARY")

print(df.describe(include="all").to_string())

# ==========================================
# 10. MEMORY USAGE
# ==========================================

print("\n[10] MEMORY USAGE")

print("Memory Usage (MB):",
      round(df.memory_usage(deep=True).sum() / (1024 ** 2), 2))

# ==========================================
# COMPLETION
# ==========================================

print("\n" + "=" * 65)
print("       DATASET INSPECTION COMPLETED")
print("=" * 65)