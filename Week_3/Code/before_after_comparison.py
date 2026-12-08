import pandas as pd
import os

# Load Original Dataset
raw_file = "Week_2/Dataset/beauty_reviews.csv"

# Load Final Processed Dataset
processed_file = "Week_3/Output/final_processed_beauty_reviews.csv"

raw_df = pd.read_csv(raw_file)
processed_df = pd.read_csv(processed_file)

# Calculate Dataset Information
comparison = {
    "Metric": [
        "Total Records",
        "Total Columns",
        "Missing Values",
        "Duplicate Records",
        "Invalid Ratings",
        "Negative Helpful Votes"
    ],

    "Before Cleaning": [
        len(raw_df),
        len(raw_df.columns),
        raw_df.isnull().sum().sum(),
        raw_df.duplicated().sum(),
        ((raw_df["rating"] < 1) | (raw_df["rating"] > 5)).sum(),
        (raw_df["helpful_votes"] < 0).sum()
    ],

    "After Cleaning": [
        len(processed_df),
        len(processed_df.columns),
        processed_df.isnull().sum().sum(),
        processed_df.duplicated().sum(),
        ((processed_df["rating"] < 1) | (processed_df["rating"] > 5)).sum(),
        (processed_df["helpful_votes"] < 0).sum()
    ]
}

comparison_df = pd.DataFrame(comparison)

# Display Comparison
print("\nBEFORE AND AFTER DATA COMPARISON")
print("=" * 60)

print(comparison_df.to_string(index=False))

# Save Comparison Report
os.makedirs("Week_3/Reports", exist_ok=True)

comparison_df.to_csv(
    "Week_3/Reports/before_after_comparison.csv",
    index=False
)

print("\nComparison Report Saved Successfully!")