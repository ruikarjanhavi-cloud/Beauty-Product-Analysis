
# ==============================================
# BEAUTY PRODUCT ANALYSIS
# WEEK 3 - OUTLIER DETECTION
# ==============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Load Cleaned Dataset

input_file = "Week_3/Output/cleaned_beauty_reviews.csv"

df = pd.read_csv(input_file)

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# 2. Select Numerical Columns

columns = ["rating", "helpful_votes"]

# 3. Create Output Folders

os.makedirs("Week_3/Output", exist_ok=True)
os.makedirs("Week_3/Reports", exist_ok=True)

# 4. Detect Outliers Using IQR Method

outlier_report = []

for column in columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Q1:", Q1)
    print("Q3:", Q3)
    print("IQR:", IQR)
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Outliers Found:", len(outliers))

    outlier_report.append({
        "Column": column,
        "Q1": Q1,
        "Q3": Q3,
        "IQR": IQR,
        "Lower Limit": lower_limit,
        "Upper Limit": upper_limit,
        "Outliers Found": len(outliers)
    })

# 5. Create Boxplots

plt.figure(figsize=(10, 5))

sns.boxplot(data=df[columns])

plt.title("Outlier Detection - Beauty Product Reviews")
plt.ylabel("Values")

plt.savefig(
    "Week_3/Output/outlier_boxplot.png",
    bbox_inches="tight"
)

plt.close()

# 6. Save Outlier Report

report = pd.DataFrame(outlier_report)

report.to_csv(
    "Week_3/Reports/outlier_report.csv",
    index=False
)

# 7. Save Detected Outlier Records

outlier_mask = pd.Series(False, index=df.index)

for column in columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outlier_mask |= (
        (df[column] < lower) |
        (df[column] > upper)
    )

df[outlier_mask].to_csv(
    "Week_3/Output/detected_outliers.csv",
    index=False
)

print("\nOutlier Detection Completed!")
print("Boxplot saved successfully!")
print("Outlier Report saved successfully!")
