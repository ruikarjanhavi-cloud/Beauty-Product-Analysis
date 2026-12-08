
# ==============================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - DATA NORMALIZATION
# ==============================================

import pandas as pd
import numpy as np
import os

from sklearn.preprocessing import MinMaxScaler

# 1. Load Standardized Dataset

input_file = "Week_3/Output/standardized_beauty_reviews.csv"

df = pd.read_csv(input_file)

print("Dataset Loaded Successfully!")
print("Original Shape:", df.shape)

# 2. Select Numerical Columns

numerical_columns = [
    "rating",
    "helpful_votes"
]

# 3. Initialize MinMaxScaler

scaler = MinMaxScaler()

# 4. Apply Normalization

normalized_values = scaler.fit_transform(
    df[numerical_columns]
)

# 5. Create New Normalized Columns

df["rating_normalized"] = normalized_values[:, 0]

df["helpful_votes_normalized"] = normalized_values[:, 1]

# 6. Display Original and Normalized Values

print("\nOriginal and Normalized Values:")

print(
    df[
        [
            "rating",
            "rating_normalized",
            "helpful_votes",
            "helpful_votes_normalized"
        ]
    ].head(10)
)

# 7. Check Normalization Range

print("\nNormalized Data Statistics:")

print(
    df[
        [
            "rating_normalized",
            "helpful_votes_normalized"
        ]
    ].describe()
)

# 8. Save Normalized Dataset

os.makedirs("Week_3/Output", exist_ok=True)

output_file = (
    "Week_3/Output/normalized_beauty_reviews.csv"
)

df.to_csv(output_file, index=False)

# 9. Save Normalization Report

os.makedirs("Week_3/Reports", exist_ok=True)

with open(
    "Week_3/Reports/normalization_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("DATA NORMALIZATION REPORT\n")
    file.write("=" * 40 + "\n\n")

    file.write("Normalization Method: MinMaxScaler\n\n")

    file.write("Normalized Columns:\n")
    file.write("1. rating_normalized\n")
    file.write("2. helpful_votes_normalized\n\n")

    file.write("Statistical Summary:\n")

    file.write(
        df[
            [
                "rating_normalized",
                "helpful_votes_normalized"
            ]
        ].describe().to_string()
    )

print("\n================================")
print("NORMALIZATION COMPLETED!")
print("================================")

print("Final Shape:", df.shape)

print("Saved:", output_file)
