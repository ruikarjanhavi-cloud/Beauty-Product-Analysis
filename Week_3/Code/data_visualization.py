import pandas as pd
import matplotlib.pyplot as plt
import os

# Create Graphs folder
os.makedirs("Week_3/Output/Graphs", exist_ok=True)

# Load datasets
raw_df = pd.read_csv("Week_2/Dataset/beauty_reviews.csv")

clean_df = pd.read_csv(
    "Week_3/Output/final_processed_beauty_reviews.csv"
)

# Calculate values
records = [len(raw_df), len(clean_df)]

missing = [
    raw_df.isnull().sum().sum(),
    clean_df.isnull().sum().sum()
]

duplicates = [
    raw_df.duplicated().sum(),
    clean_df.duplicated().sum()
]

labels = ["Before Cleaning", "After Cleaning"]


# --------------------------------
# GRAPH 1: RECORDS COMPARISON
# --------------------------------

plt.figure(figsize=(8, 5))

plt.bar(labels, records)

plt.title("Before vs After - Total Records")
plt.ylabel("Number of Records")

for i, value in enumerate(records):
    plt.text(i, value, str(value), ha="center", va="bottom")

plt.tight_layout()

plt.savefig(
    "Week_3/Output/Graphs/records_comparison.png"
)

plt.close()


# --------------------------------
# GRAPH 2: MISSING VALUES
# --------------------------------

plt.figure(figsize=(8, 5))

plt.bar(labels, missing)

plt.title("Before vs After - Missing Values")
plt.ylabel("Number of Missing Values")

for i, value in enumerate(missing):
    plt.text(i, value, str(value), ha="center", va="bottom")

plt.tight_layout()

plt.savefig(
    "Week_3/Output/Graphs/missing_values_comparison.png"
)

plt.close()


# --------------------------------
# GRAPH 3: DUPLICATE RECORDS
# --------------------------------

plt.figure(figsize=(8, 5))

plt.bar(labels, duplicates)

plt.title("Before vs After - Duplicate Records")
plt.ylabel("Number of Duplicate Records")

for i, value in enumerate(duplicates):
    plt.text(i, value, str(value), ha="center", va="bottom")

plt.tight_layout()

plt.savefig(
    "Week_3/Output/Graphs/duplicates_comparison.png"
)

plt.close()


print("\n================================")
print("DATA VISUALIZATION COMPLETED!")
print("================================")

print("3 Graphs Created Successfully!")

print("Location: Week_3/Output/Graphs/")