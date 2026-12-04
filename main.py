import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned reviews
df = pd.read_csv(
    "data/processed/cleaned_reviews.csv",
    low_memory=False
)

# Remove missing skin types
skin_df = df.dropna(subset=["skin_type"]).copy()

# Skin type analysis
skin_analysis = skin_df.groupby("skin_type").agg(
    Total_Reviews=("rating", "count"),
    Average_Rating=("rating", "mean")
).reset_index()

skin_analysis = skin_analysis.sort_values(
    by="Total_Reviews", ascending=False
)

print("\n--- SKIN TYPE ANALYSIS ---")
print(skin_analysis)

# Save analysis
os.makedirs("data/processed", exist_ok=True)

skin_analysis.to_csv(
    "data/processed/skin_type_analysis.csv",
    index=False
)

# Create graph
os.makedirs("reports/graphs", exist_ok=True)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=skin_analysis,
    x="Total_Reviews",
    y="skin_type"
)

plt.title("Customer Reviews by Skin Type")
plt.xlabel("Total Reviews")
plt.ylabel("Skin Type")
plt.tight_layout()

plt.savefig("reports/graphs/skin_type_analysis.png")
plt.show()

print("\nSkin Type Analysis Completed Successfully!")