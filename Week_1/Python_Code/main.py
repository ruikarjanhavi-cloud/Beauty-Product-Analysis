import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "Dataset" / "processed" / "cleaned_reviews.csv"
RESULT_PATH = BASE_DIR / "Analysis_Results" / "skin_type_analysis.csv"
GRAPH_PATH = BASE_DIR / "Graphs" / "skin_type_analysis.png"

# Load dataset
df = pd.read_csv(DATA_PATH, low_memory=False)

# Remove missing skin types
skin_df = df.dropna(subset=["skin_type"]).copy()

# Skin type analysis
skin_analysis = skin_df.groupby("skin_type").agg(
    Total_Reviews=("rating", "count"),
    Average_Rating=("rating", "mean")
).reset_index()

skin_analysis = skin_analysis.sort_values(
    by="Total_Reviews",
    ascending=False
)

print("\n--- SKIN TYPE ANALYSIS ---")
print(skin_analysis)

# Save analysis
skin_analysis.to_csv(RESULT_PATH, index=False)

# Create graph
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

plt.savefig(GRAPH_PATH)
plt.show()

print("\nSkin Type Analysis Completed Successfully!")