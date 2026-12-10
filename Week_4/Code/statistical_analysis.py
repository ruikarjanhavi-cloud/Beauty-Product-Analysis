import pandas as pd
import numpy as np
import os
from scipy import stats

# ==========================================
# WEEK 4 - ADVANCED STATISTICAL ANALYSIS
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

# Output Directory
OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "Week_4",
    "Output"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("=" * 65)
print("       ADVANCED STATISTICAL ANALYSIS")
print("=" * 65)

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv(DATA_PATH)

print("\nDataset Loaded Successfully!")
print("Total Records:", len(df))

# ==========================================
# 2. SELECT NUMERICAL COLUMNS
# ==========================================

numeric_columns = [
    "rating",
    "helpful_votes",
    "rating_normalized",
    "helpful_votes_normalized"
]

print("\nNumerical Columns Selected:")
print(numeric_columns)

# ==========================================
# 3. DESCRIPTIVE STATISTICS
# ==========================================

print("\n[1] DESCRIPTIVE STATISTICS")

descriptive_stats = df[numeric_columns].describe()

print(descriptive_stats)

# ==========================================
# 4. MEAN, MEDIAN AND MODE
# ==========================================

print("\n[2] CENTRAL TENDENCY")

for col in numeric_columns:

    print("\nColumn:", col)

    print("Mean:", df[col].mean())

    print("Median:", df[col].median())

    print("Mode:", df[col].mode().iloc[0])

# ==========================================
# 5. VARIANCE AND STANDARD DEVIATION
# ==========================================

print("\n[3] DATA VARIATION")

for col in numeric_columns:

    print("\nColumn:", col)

    print("Variance:", df[col].var())

    print("Standard Deviation:", df[col].std())

# ==========================================
# 6. SKEWNESS ANALYSIS
# ==========================================

print("\n[4] SKEWNESS ANALYSIS")

for col in numeric_columns:

    skewness = df[col].skew()

    print("\nColumn:", col)

    print("Skewness:", skewness)

    if skewness > 0:
        print("Distribution: Positively Skewed")

    elif skewness < 0:
        print("Distribution: Negatively Skewed")

    else:
        print("Distribution: Approximately Symmetric")

# ==========================================
# 7. KURTOSIS ANALYSIS
# ==========================================

print("\n[5] KURTOSIS ANALYSIS")

for col in numeric_columns:

    kurtosis = df[col].kurtosis()

    print("\nColumn:", col)

    print("Kurtosis:", kurtosis)

# ==========================================
# 8. PERCENTILE ANALYSIS
# ==========================================

print("\n[6] PERCENTILE ANALYSIS")

for col in numeric_columns:

    print("\nColumn:", col)

    print("25th Percentile:", df[col].quantile(0.25))

    print("50th Percentile:", df[col].quantile(0.50))

    print("75th Percentile:", df[col].quantile(0.75))

# ==========================================
# 9. VERIFIED PURCHASE ANALYSIS
# ==========================================

print("\n[7] VERIFIED PURCHASE ANALYSIS")

purchase_counts = df["verified_purchase"].value_counts()

print(purchase_counts)

print("\nVerified Purchase Percentage:")

print(
    round(
        df["verified_purchase"].mean() * 100,
        2
    ),
    "%"
)

# ==========================================
# 10. RATING DISTRIBUTION
# ==========================================

print("\n[8] RATING DISTRIBUTION")

print(df["rating"].value_counts().sort_index())

# ==========================================
# 11. CORRELATION
# ==========================================

print("\n[9] CORRELATION ANALYSIS")

correlation = df[numeric_columns].corr()

print(correlation)

# ==========================================
# 12. SAVE STATISTICAL REPORT
# ==========================================

summary = pd.DataFrame({
    "Mean": df[numeric_columns].mean(),
    "Median": df[numeric_columns].median(),
    "Mode": df[numeric_columns].mode().iloc[0],
    "Standard_Deviation": df[numeric_columns].std(),
    "Variance": df[numeric_columns].var(),
    "Skewness": df[numeric_columns].skew(),
    "Kurtosis": df[numeric_columns].kurt(),
    "Minimum": df[numeric_columns].min(),
    "Maximum": df[numeric_columns].max()
})

OUTPUT_PATH = os.path.join(
    OUTPUT_DIR,
    "statistical_summary.csv"
)

summary.to_csv(OUTPUT_PATH)

print("\nStatistical Summary Saved Successfully!")

# ==========================================
# COMPLETION
# ==========================================

print("\n" + "=" * 65)

print("ADVANCED STATISTICAL ANALYSIS COMPLETED")

print("=" * 65)