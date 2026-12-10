import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# WEEK 4 - DATA VISUALIZATION
# BEAUTY & WELLNESS DATA ANALYSIS
# ==========================================

# Project Base Directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# Dataset Path
DATA_PATH = os.path.join(
    BASE_DIR,
    "Week_3",
    "Output",
    "final_processed_beauty_reviews.csv"
)

# Graph Output Directory
GRAPH_DIR = os.path.join(
    BASE_DIR,
    "Week_4",
    "Graphs"
)

os.makedirs(GRAPH_DIR, exist_ok=True)

# Load Dataset
df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("       WEEK 4 - DATA VISUALIZATION")
print("=" * 60)

sns.set_theme(style="whitegrid")

# ==========================================
# GRAPH 1: RATING DISTRIBUTION
# ==========================================

print("\n[1] Creating Rating Distribution Graph")

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="rating",
    bins=np.arange(0.5, 6.5, 1),
    kde=False
)

plt.title("Customer Rating Distribution",
          fontsize=16)

plt.xlabel("Product Rating")

plt.ylabel("Number of Reviews")

plt.xticks([1, 2, 3, 4, 5])

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "rating_distribution.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 2: RATING COUNT BAR CHART
# ==========================================

print("[2] Creating Rating Count Chart")

plt.figure(figsize=(9, 6))

rating_counts = df["rating"].value_counts().sort_index()

sns.barplot(
    x=rating_counts.index,
    y=rating_counts.values
)

plt.title("Number of Reviews by Rating")

plt.xlabel("Rating")

plt.ylabel("Review Count")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "rating_count.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 3: VERIFIED PURCHASE ANALYSIS
# ==========================================

print("[3] Creating Verified Purchase Chart")

purchase_counts = df["verified_purchase"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    purchase_counts.values,
    labels=["Verified", "Not Verified"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Verified vs Non-Verified Purchases")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "verified_purchase.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 4: HELPFUL VOTES DISTRIBUTION
# ==========================================

print("[4] Creating Helpful Votes Distribution")

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="helpful_votes",
    bins=50
)

plt.title("Helpful Votes Distribution")

plt.xlabel("Helpful Votes")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "helpful_votes_distribution.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 5: HELPFUL VOTES BOXPLOT
# ==========================================

print("[5] Creating Helpful Votes Boxplot")

plt.figure(figsize=(10, 5))

sns.boxplot(
    x=df["helpful_votes"]
)

plt.title("Outlier Detection in Helpful Votes")

plt.xlabel("Helpful Votes")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "helpful_votes_boxplot.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 6: CORRELATION HEATMAP
# ==========================================

print("[6] Creating Correlation Heatmap")

# Original numerical columns only
numeric_columns = [
    "rating",
    "helpful_votes"
]

correlation = df[numeric_columns].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".3f",
    square=True
)

plt.title("Beauty Product Review Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "correlation_heatmap.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 7: REVIEW LENGTH DISTRIBUTION
# ==========================================

print("[7] Creating Review Length Distribution")

df["review_length"] = (
    df["review_text"]
    .fillna("")
    .astype(str)
    .str.split()
    .str.len()
)

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="review_length",
    bins=50,
    kde=True
)

plt.title("Customer Review Length Distribution")

plt.xlabel("Number of Words")

plt.ylabel("Frequency")

plt.xlim(0, df["review_length"].quantile(0.99))

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "review_length_distribution.png"),
    dpi=300
)

plt.close()

# ==========================================
# GRAPH 8: MONTHLY REVIEW TREND
# ==========================================

print("[8] Creating Monthly Review Trend")

df["review_date"] = pd.to_datetime(
    df["review_date"],
    errors="coerce",
    utc=True
)

monthly_reviews = (
    df.dropna(subset=["review_date"])
    .set_index("review_date")
    .resample("ME")
    .size()
)

plt.figure(figsize=(13, 6))

plt.plot(
    monthly_reviews.index,
    monthly_reviews.values,
    marker="o"
)

plt.title("Monthly Customer Review Trend")

plt.xlabel("Review Date")

plt.ylabel("Number of Reviews")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    os.path.join(GRAPH_DIR, "monthly_review_trend.png"),
    dpi=300
)

plt.close()

# ==========================================
# COMPLETION
# ==========================================

print("\n" + "=" * 60)

print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")

print("Total Graphs Generated: 8")

print("Saved Location:", GRAPH_DIR)

print("=" * 60)