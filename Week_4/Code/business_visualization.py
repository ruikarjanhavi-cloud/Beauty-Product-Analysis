import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("       BEAUTY PRODUCT DATA VISUALIZATION")
print("=" * 60)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "Output", "transformed_beauty_reviews.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "Visualizations")

os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(INPUT_FILE)

sns.set_theme(style="whitegrid")

# 1. Rating Distribution

plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="rating")

plt.title("Customer Rating Distribution")
plt.xlabel("Product Rating")
plt.ylabel("Number of Reviews")

plt.savefig(os.path.join(OUTPUT_DIR, "rating_distribution.png"))
plt.close()


# 2. Customer Satisfaction

positive = (df["rating"] >= 4).sum()
negative = (df["rating"] <= 2).sum()
neutral = (df["rating"] == 3).sum()

labels = ["Positive", "Negative", "Neutral"]
values = [positive, negative, neutral]

plt.figure(figsize=(7, 7))

plt.pie(
    values,
    labels=labels,
    autopct="%1.2f%%",
    startangle=90
)

plt.title("Customer Satisfaction Analysis")

plt.savefig(os.path.join(OUTPUT_DIR, "customer_satisfaction.png"))
plt.close()


# 3. Average Rating

plt.figure(figsize=(7, 5))

sns.barplot(
    x=["Average Rating"],
    y=[df["rating"].mean()]
)

plt.title("Average Customer Rating")
plt.ylabel("Rating out of 5")

plt.ylim(0, 5)

plt.savefig(os.path.join(OUTPUT_DIR, "average_rating.png"))
plt.close()


# 4. Review Length Distribution

if "review_length" in df.columns:

    plt.figure(figsize=(8, 5))

    sns.histplot(df["review_length"], bins=30, kde=True)

    plt.title("Review Length Distribution")
    plt.xlabel("Review Length")
    plt.ylabel("Frequency")

    plt.savefig(
        os.path.join(OUTPUT_DIR, "review_length_distribution.png")
    )

    plt.close()


# 5. Verified Purchase Analysis

if "verified_purchase" in df.columns:

    plt.figure(figsize=(7, 5))

    sns.barplot(
        data=df,
        x="verified_purchase",
        y="rating"
    )

    plt.title("Verified Purchase vs Average Rating")
    plt.xlabel("Verified Purchase")
    plt.ylabel("Average Rating")

    plt.savefig(
        os.path.join(OUTPUT_DIR, "verified_purchase_analysis.png")
    )

    plt.close()


print("\nAll Visualizations Generated Successfully!")
print("Output Folder:", OUTPUT_DIR)

print("\nGenerated Graphs:")
for file in os.listdir(OUTPUT_DIR):
    print(file)

print("\n" + "=" * 60)
print("       VISUALIZATION COMPLETED")
print("=" * 60)