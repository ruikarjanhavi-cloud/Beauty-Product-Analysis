import pandas as pd

df = pd.read_csv(
    "Week_2/Dataset/beauty_reviews.csv"
)

print("First 20 Review Dates:")
print(df["review_date"].head(20))

print("\nMinimum Date:")
print(df["review_date"].min())

print("\nMaximum Date:")
print(df["review_date"].max())