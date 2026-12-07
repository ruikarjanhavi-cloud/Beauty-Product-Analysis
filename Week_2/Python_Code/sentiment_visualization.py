
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 50)
print("SENTIMENT ANALYSIS VISUALIZATION")
print("=" * 50)

df = pd.read_csv("Dataset/sentiment_analyzed_reviews.csv")

os.makedirs("Graphs", exist_ok=True)

sns.set_theme(style="whitegrid")

# Graph 1: Sentiment Distribution
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="sentiment",
    order=["Positive", "Neutral", "Negative"]
)

plt.title("Beauty Product Customer Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")

plt.savefig("Graphs/sentiment_distribution.png")
plt.close()

print("Graph 1 Saved Successfully!")

# Graph 2: Sentiment Percentage
sentiment_percentage = (
    df["sentiment"].value_counts(normalize=True) * 100
)

plt.figure(figsize=(8, 6))

plt.pie(
    sentiment_percentage,
    labels=sentiment_percentage.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Sentiment Percentage")

plt.savefig("Graphs/sentiment_percentage.png")
plt.close()

print("Graph 2 Saved Successfully!")

print("\nAll Sentiment Graphs Created Successfully!")
print("Check Week_2/Graphs Folder")
