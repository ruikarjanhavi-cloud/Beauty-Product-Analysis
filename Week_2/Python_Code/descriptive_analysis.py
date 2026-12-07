import pandas as pd

print("=" * 55)
print("BEAUTY PRODUCT DESCRIPTIVE STATISTICAL ANALYSIS")
print("=" * 55)

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_beauty_reviews.csv")

# 1. Basic Information
print("\n1. DATASET INFORMATION")

print("Total Reviews:", len(df))
print("Total Products:", df["product_id"].nunique())
print("Total Users:", df["user_id"].nunique())

# 2. Rating Statistics
print("\n2. RATING STATISTICS")

print("Average Rating:", round(df["rating"].mean(), 2))
print("Median Rating:", df["rating"].median())
print("Minimum Rating:", df["rating"].min())
print("Maximum Rating:", df["rating"].max())
print("Standard Deviation:", round(df["rating"].std(), 2))

# 3. Rating Distribution
print("\n3. RATING DISTRIBUTION")

rating_counts = df["rating"].value_counts().sort_index()

print(rating_counts)

# 4. Verified Purchases
print("\n4. VERIFIED PURCHASE ANALYSIS")

verified = df["verified_purchase"].value_counts()

print(verified)

# 5. Helpful Votes
print("\n5. HELPFUL VOTES")

print("Average Helpful Votes:",
      round(df["helpful_votes"].mean(), 2))

print("Maximum Helpful Votes:",
      df["helpful_votes"].max())

# 6. Save Statistical Report
with open(
    "Analysis_Results/descriptive_statistics.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("BEAUTY PRODUCT DESCRIPTIVE STATISTICS\n")
    file.write("=" * 45 + "\n\n")

    file.write(f"Total Reviews: {len(df)}\n")
    file.write(f"Total Products: {df['product_id'].nunique()}\n")
    file.write(f"Total Users: {df['user_id'].nunique()}\n")

    file.write(
        f"\nAverage Rating: {df['rating'].mean():.2f}\n"
    )

    file.write(
        f"Median Rating: {df['rating'].median()}\n"
    )

    file.write(
        f"Standard Deviation: {df['rating'].std():.2f}\n"
    )

    file.write("\nRating Distribution:\n")
    file.write(rating_counts.to_string())

    file.write("\n\nVerified Purchase Distribution:\n")
    file.write(verified.to_string())

print("\nStatistical Analysis Completed!")
print("Report Saved Successfully!")