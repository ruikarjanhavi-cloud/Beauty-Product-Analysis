
import pandas as pd
import os

print("=" * 65)
print("          BEAUTY PRODUCT BUSINESS INSIGHTS")
print("=" * 65)

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "Output", "transformed_beauty_reviews.csv"
)

REPORT_DIR = os.path.join(BASE_DIR, "Reports")
os.makedirs(REPORT_DIR, exist_ok=True)

# Load Dataset
df = pd.read_csv(INPUT_FILE)

print("\nDataset Loaded Successfully!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# 1. Overall Rating Analysis
if "rating" in df.columns:

    print("\n[1] OVERALL RATING ANALYSIS")

    print(df["rating"].describe())

    rating_summary = df["rating"].value_counts().sort_index()

    rating_summary.to_csv(
        os.path.join(REPORT_DIR, "rating_analysis.csv")
    )

# 2. Product Analysis
product_col = next(
    (c for c in ["product_title", "product_name",
                 "parent_asin", "asin", "product_id"]
     if c in df.columns),
    None
)

if product_col and "rating" in df.columns:

    print("\n[2] TOP RATED PRODUCTS")

    product_analysis = df.groupby(product_col).agg(
        Average_Rating=("rating", "mean"),
        Total_Reviews=("rating", "count")
    ).reset_index()

    product_analysis = product_analysis[
        product_analysis["Total_Reviews"] >= 5
    ]

    product_analysis = product_analysis.sort_values(
        "Average_Rating", ascending=False
    )

    product_analysis.head(10).to_csv(
        os.path.join(REPORT_DIR, "top_rated_products.csv"),
        index=False
    )

    print(product_analysis.head(10))

# 3. Verified Purchase Analysis
if "verified_purchase" in df.columns:

    print("\n[3] VERIFIED PURCHASE ANALYSIS")

    if "rating" in df.columns:

        verified_analysis = df.groupby(
            "verified_purchase"
        )["rating"].mean().reset_index()

        verified_analysis.to_csv(
            os.path.join(REPORT_DIR, "verified_purchase_analysis.csv"),
            index=False
        )

        print(verified_analysis)

# 4. Helpful Reviews Analysis
helpful_col = next(
    (c for c in ["helpful_vote", "helpful_votes"]
     if c in df.columns),
    None
)

if helpful_col:

    print("\n[4] HELPFUL REVIEW ANALYSIS")

    print("Total Helpful Votes:", df[helpful_col].sum())

    helpful_reviews = df.nlargest(10, helpful_col)

    helpful_reviews.to_csv(
        os.path.join(REPORT_DIR, "most_helpful_reviews.csv"),
        index=False
    )

# 5. Positive and Negative Review Analysis
if "rating" in df.columns:

    print("\n[5] CUSTOMER SATISFACTION ANALYSIS")

    positive = (df["rating"] >= 4).sum()
    negative = (df["rating"] <= 2).sum()
    neutral = (df["rating"] == 3).sum()

    satisfaction = pd.DataFrame({
        "Category": ["Positive", "Negative", "Neutral"],
        "Reviews": [positive, negative, neutral]
    })

    satisfaction["Percentage"] = (
        satisfaction["Reviews"] / len(df) * 100
    ).round(2)

    satisfaction.to_csv(
        os.path.join(REPORT_DIR, "customer_satisfaction.csv"),
        index=False
    )

    print(satisfaction)

# 6. Business Recommendations
recommendations = []

if "rating" in df.columns:

    avg_rating = df["rating"].mean()

    if avg_rating >= 4:
        recommendations.append(
            "Overall customer satisfaction is high."
        )
    else:
        recommendations.append(
            "Improve product quality and customer experience."
        )

    if negative > 0:
        recommendations.append(
            "Analyze negative reviews to identify product issues."
        )

recommendations.extend([
    "Focus on products with consistently high customer ratings.",
    "Use helpful customer reviews to understand buying preferences.",
    "Monitor verified purchase feedback for product improvements."
])

with open(
    os.path.join(REPORT_DIR, "business_recommendations.txt"),
    "w",
    encoding="utf-8"
) as file:

    file.write("BEAUTY PRODUCT BUSINESS RECOMMENDATIONS\n")
    file.write("=" * 50 + "\n\n")

    for i, recommendation in enumerate(recommendations, 1):
        file.write(f"{i}. {recommendation}\n")

print("\nBusiness Insights Generated Successfully!")

print("\nReports Saved In:", REPORT_DIR)

print("\n" + "=" * 65)
print("             ANALYSIS COMPLETED")
print("=" * 65)
