import pandas as pd

raw_file = "Week_2/Dataset/beauty_reviews.csv"
processed_file = "Week_3/Output/final_processed_beauty_reviews.csv"

raw_df = pd.read_csv(raw_file)
df = pd.read_csv(processed_file)

print("\nMISSING VALUES IN FINAL DATASET")
print(df.isnull().sum())

print("\nVERIFIED PURCHASE VALUES IN RAW DATA")
print(raw_df["verified_purchase"].value_counts(dropna=False))

print("\nVERIFIED PURCHASE VALUES AFTER PIPELINE")
print(df["verified_purchase"].value_counts(dropna=False))