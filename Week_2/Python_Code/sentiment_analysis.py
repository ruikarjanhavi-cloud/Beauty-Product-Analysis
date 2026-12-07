
import pandas as pd
from nltk.sentiment import SentimentIntensityAnalyzer
import os

print("=" * 55)
print("BEAUTY PRODUCT CUSTOMER SENTIMENT ANALYSIS")
print("=" * 55)

# Load Cleaned Dataset
df = pd.read_csv("Dataset/cleaned_beauty_reviews.csv")

# Initialize VADER
sia = SentimentIntensityAnalyzer()

print("\nAnalyzing Customer Reviews...")

# Calculate Sentiment Score
df["sentiment_score"] = df["review_text"].apply(
    lambda review: sia.polarity_scores(str(review))["compound"]
)

# Classify Sentiment
def classify_sentiment(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["sentiment_score"].apply(classify_sentiment)

# Sentiment Distribution
sentiment_counts = df["sentiment"].value_counts()

print("\nSENTIMENT ANALYSIS RESULTS")
print("-" * 40)
print(sentiment_counts)

# Calculate Percentage
sentiment_percentage = (
    df["sentiment"].value_counts(normalize=True) * 100
)

print("\nSENTIMENT PERCENTAGE")
print("-" * 40)

for sentiment, percentage in sentiment_percentage.items():
    print(f"{sentiment}: {percentage:.2f}%")

# Save Results
os.makedirs("Analysis_Results", exist_ok=True)

df.to_csv(
    "Dataset/sentiment_analyzed_reviews.csv",
    index=False
)

# Save Sentiment Report
with open(
    "Analysis_Results/sentiment_analysis_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("BEAUTY PRODUCT SENTIMENT ANALYSIS REPORT\n")
    file.write("=" * 45 + "\n\n")

    file.write(f"Total Reviews: {len(df)}\n\n")

    file.write("Sentiment Counts:\n")
    file.write(sentiment_counts.to_string())

    file.write("\n\nSentiment Percentages:\n")
    file.write(sentiment_percentage.round(2).to_string())

print("\nSentiment Analysis Completed Successfully!")
print("Analyzed Dataset Saved Successfully!")
print("Report Saved Successfully!")
