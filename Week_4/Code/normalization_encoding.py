
import os
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler

print("=" * 65)
print("       FEATURE TRANSFORMATION")
print("=" * 65)

# Project Base Directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Input and Output Paths
INPUT_PATH = os.path.join(
    BASE_DIR,
    "Week_4",
    "Output",
    "engineered_beauty_reviews.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "Week_4", "Output")
REPORT_DIR = os.path.join(BASE_DIR, "Week_4", "Reports")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Load Dataset
df = pd.read_csv(INPUT_PATH)

print("\nDataset Loaded Successfully!")
print("Original Records:", len(df))
print("Original Columns:", len(df.columns))

# Work on a copy
df_transformed = df.copy()

# --------------------------------------------------
# 1. SELECT NUMERICAL FEATURES
# --------------------------------------------------

numerical_features = [
    "review_length",
    "title_length",
    "customer_review_count",
    "review_year",
    "review_month",
    "review_day",
    "review_dayofweek",
    "review_engagement",
    "product_review_count"
]

numerical_features = [
    col for col in numerical_features if col in df_transformed.columns
]

print("\n[1] Numerical Features Selected:")
print(numerical_features)

# --------------------------------------------------
# 2. HANDLE MISSING VALUES
# --------------------------------------------------

print("\n[2] Handling Missing Values")

for col in numerical_features:
    df_transformed[col] = pd.to_numeric(
        df_transformed[col], errors="coerce"
    )

    df_transformed[col] = df_transformed[col].fillna(
        df_transformed[col].median()
    )

print("Missing values handled successfully!")

# --------------------------------------------------
# 3. STANDARDIZATION
# --------------------------------------------------

print("\n[3] Applying Standardization")

standard_scaler = StandardScaler()

standardized_data = standard_scaler.fit_transform(
    df_transformed[numerical_features]
)

for index, col in enumerate(numerical_features):
    df_transformed[col + "_standardized"] = standardized_data[:, index]

print("Standardization completed!")

# --------------------------------------------------
# 4. MIN-MAX NORMALIZATION
# --------------------------------------------------

print("\n[4] Applying Min-Max Normalization")

minmax_scaler = MinMaxScaler()

normalized_data = minmax_scaler.fit_transform(
    df_transformed[numerical_features]
)

for index, col in enumerate(numerical_features):
    df_transformed[col + "_minmax"] = normalized_data[:, index]

print("Min-Max Normalization completed!")

# --------------------------------------------------
# 5. ONE-HOT ENCODING
# --------------------------------------------------

print("\n[5] Applying One-Hot Encoding")

categorical_features = [
    "rating_category",
    "review_sentiment"
]

categorical_features = [
    col for col in categorical_features
    if col in df_transformed.columns
]

df_transformed = pd.get_dummies(
    df_transformed,
    columns=categorical_features,
    prefix=categorical_features,
    dtype=int
)

print("One-Hot Encoding completed!")

# --------------------------------------------------
# 6. SAVE TRANSFORMED DATASET
# --------------------------------------------------

output_file = os.path.join(
    OUTPUT_DIR,
    "transformed_beauty_reviews.csv"
)

df_transformed.to_csv(output_file, index=False)

# --------------------------------------------------
# 7. SAVE TRANSFORMATION REPORT
# --------------------------------------------------

report = pd.DataFrame({
    "Feature": numerical_features,
    "Standardization_Method": ["StandardScaler"] * len(numerical_features),
    "Normalization_Method": ["MinMaxScaler"] * len(numerical_features)
})

report_file = os.path.join(
    REPORT_DIR,
    "feature_transformation_report.csv"
)

report.to_csv(report_file, index=False)

# --------------------------------------------------
# 8. DISPLAY RESULTS
# --------------------------------------------------

print("\n[6] TRANSFORMATION PREVIEW")

print(
    df_transformed[
        numerical_features[:3]
        + [numerical_features[0] + "_standardized"]
        + [numerical_features[0] + "_minmax"]
    ].head()
)

print("\n[7] FINAL DATASET INFORMATION")

print("Original Columns:", len(df.columns))
print("Transformed Columns:", len(df_transformed.columns))
print("Total Records:", len(df_transformed))

print("\nOutput File:", output_file)
print("Report File:", report_file)

print("\n" + "=" * 65)
print("FEATURE TRANSFORMATION COMPLETED SUCCESSFULLY!")
print("=" * 65)
