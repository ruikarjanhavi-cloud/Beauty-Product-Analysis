import gzip
import json
import pandas as pd
import os

print("=" * 50)
print("BEAUTY PRODUCT DATASET CONVERSION")
print("=" * 50)

# Input and Output Paths
input_file = "Dataset/All_Beauty.jsonl.gz"

output_file = "Dataset/beauty_reviews.csv"

# Number of records to collect
sample_size = 20000

reviews = []

print("\nReading Dataset...")

try:

    with gzip.open(input_file, "rt", encoding="utf-8") as file:

        for i, line in enumerate(file):

            if i >= sample_size:
                break

            data = json.loads(line)

            review = {

                "product_id": data.get("asin"),

                "parent_product_id": data.get("parent_asin"),

                "user_id": data.get("user_id"),

                "rating": data.get("rating"),

                "review_title": data.get("title"),

                "review_text": data.get("text"),

                "review_date": data.get("timestamp"),

                "helpful_votes": data.get("helpful_vote"),

                "verified_purchase": data.get("verified_purchase")

            }

            reviews.append(review)

    # Convert to DataFrame
    df = pd.DataFrame(reviews)

    # Save as CSV
    df.to_csv(output_file, index=False)

    print("\nDataset Conversion Successful!")

    print("\nTotal Records:", len(df))

    print("\nDataset Columns:")
    print(df.columns.tolist())

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nCSV File Saved At:")
    print(output_file)

except FileNotFoundError:

    print("\nERROR: Dataset File Not Found!")

    print("Please check the Dataset folder.")

except Exception as e:

    print("\nERROR:", e)


print("\nProcess Completed!")