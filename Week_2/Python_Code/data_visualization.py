import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 50)
print("BEAUTY PRODUCT DATA VISUALIZATION")
print("=" * 50)

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_beauty_reviews.csv")

# Create output folder
os.makedirs("Graphs", exist_ok=True)

sns.set_theme(style="whitegrid")

# --------------------------------
# GRAPH 1: Rating Distribution
# --------------------------------

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="rating"
)

plt.title("Beauty Product Rating Distribution")
plt.xlabel("Customer Rating")
plt.ylabel("Number of Reviews")

plt.savefig("Graphs/rating_distribution.png")

plt.show()

print("Graph 1 Saved Successfully!")

# --------------------------------
# GRAPH 2: Rating Percentage
# --------------------------------

rating_percentage = (
    df["rating"].value_counts(normalize=True).sort_index() * 100
)

plt.figure(figsize=(8, 6))

plt.pie(
    rating_percentage,
    labels=rating_percentage.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Rating Percentage")

plt.savefig("Graphs/rating_percentage.png")

plt.show()

print("Graph 2 Saved Successfully!")

# --------------------------------
# GRAPH 3: Verified Purchases
# --------------------------------

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="verified_purchase"
)

plt.title("Verified vs Non-Verified Purchases")
plt.xlabel("Verified Purchase")
plt.ylabel("Number of Reviews")

plt.savefig("Graphs/verified_purchases.png")

plt.show()

print("Graph 3 Saved Successfully!")

# --------------------------------
# GRAPH 4: Helpful Votes
# --------------------------------

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="helpful_votes",
    bins=30
)

plt.title("Helpful Votes Distribution")
plt.xlabel("Helpful Votes")
plt.ylabel("Frequency")

plt.savefig("Graphs/helpful_votes.png")

plt.show()

print("Graph 4 Saved Successfully!")

# --------------------------------
# GRAPH 5: Rating Boxplot
# --------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="rating"
)

plt.title("Customer Rating Boxplot")
plt.xlabel("Rating")

plt.savefig("Graphs/rating_boxplot.png")

plt.show()

print("Graph 5 Saved Successfully!")

print("\nAll Graphs Created Successfully!")
print("Check Week_2/Graphs Folder")