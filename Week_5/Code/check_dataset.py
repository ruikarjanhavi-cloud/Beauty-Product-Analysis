import pandas as pd

# Load Dataset
df = pd.read_csv(
    "Week_3/Output/final_processed_beauty_reviews.csv"
)

print("=" * 50)
print("BEAUTY PRODUCT ANALYSIS - WEEK 5")
print("=" * 50)

# Display Dataset Information
print("\n1. Dataset Loaded Successfully!")

print("\n2. Total Rows:", df.shape[0])

print("\n3. Total Columns:", df.shape[1])

print("\n4. Column Names:")
print(df.columns.tolist())

print("\n5. First 5 Records:")
print(df.head())

print("\n6. Missing Values:")
print(df.isnull().sum())

print("\n7. Dataset Information:")
print(df.info())

print("\nDATASET CHECKING COMPLETED!")