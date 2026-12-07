import pandas as pd
import os

# Project Dataset Folder
folder_path = "."

print("BEAUTY PRODUCT DATASET CHECK")
print("-" * 40)

# Find all CSV files
csv_files = []

for root, dirs, files in os.walk(folder_path):
    for file in files:
        if file.endswith(".csv"):
            csv_files.append(os.path.join(root, file))

print("\nAvailable CSV Files:")

for file in csv_files:
    print(file)

print("\nTotal CSV Files:", len(csv_files))

# Check each CSV
for file in csv_files:

    print("\n" + "=" * 50)
    print("FILE:", file)

    try:
        df = pd.read_csv(file, nrows=5)

        print("\nFirst 5 Rows:")
        print(df)

        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nDataset Shape:")
        print(df.shape)

    except Exception as e:
        print("Error:", e)

print("\nDataset Checking Completed!")