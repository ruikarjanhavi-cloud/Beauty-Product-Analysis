import pandas as pd
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION

print("=" * 55)
print("CREATING WEEK 2 FINAL REPORT")
print("=" * 55)

# Folders
os.makedirs("Documentation", exist_ok=True)

# Load datasets
df = pd.read_csv("Dataset/cleaned_beauty_reviews.csv")
sentiment_df = pd.read_csv("Dataset/sentiment_analyzed_reviews.csv")

# Create document
doc = Document()

# Page margins
section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

# Default font
style = doc.styles["Normal"]
style.font.name = "Arial"
style.font.size = Pt(10)

# Title
title = doc.add_heading(
    "WEEK 2 PROJECT REPORT",
    level=0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Data Identification, Sourcing Strategy & Initial Analysis Planning"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Project: Beauty Product Customer Review and Sentiment Analysis Using Data Science"
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Dataset: Amazon All Beauty Reviews (Amazon Reviews 2023)"
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Student: Janhavi Krushna Ruikar"
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_page_break()


# Helper functions
def heading(text):
    doc.add_heading(text, level=1)


def paragraph(text):
    doc.add_paragraph(text)


def add_table(headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Light Shading Accent 1"

    for i, header in enumerate(headers):
        table.rows[0].cells[i].text = str(header)

    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = str(value)

    doc.add_paragraph()


def add_graph(filename, caption):
    path = os.path.join("Graphs", filename)

    if os.path.exists(path):
        doc.add_picture(path, width=Inches(5.5))
        p = doc.add_paragraph(caption)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER


# 1. Introduction
heading("1. Introduction")

paragraph(
    "Beauty products are widely used by customers, and online reviews "
    "provide useful information about customer satisfaction, product "
    "quality and user experiences. This project uses data science "
    "techniques to study beauty product customer reviews and identify "
    "customer sentiment."
)

paragraph(
    "The main aim of Week 2 is to identify suitable public data sources, "
    "collect relevant data, assess its quality, perform initial cleaning "
    "and plan exploratory data analysis."
)


# 2. Objectives
heading("2. Project Objectives")

objectives = [
    "Identify reliable public datasets related to beauty products.",
    "Collect customer reviews and product ratings.",
    "Assess missing values, duplicate records and invalid ratings.",
    "Clean and preprocess the collected dataset.",
    "Perform descriptive statistical analysis.",
    "Visualize customer ratings and review patterns.",
    "Classify customer reviews into positive, negative and neutral sentiments.",
    "Evaluate how the collected data supports the project hypotheses."
]

for item in objectives:
    doc.add_paragraph(item, style="List Bullet")


# 3. Data Sources
heading("3. Data Sources and Identification")

paragraph(
    "The primary dataset was selected from the Amazon Reviews 2023 "
    "collection provided by the McAuley Lab, University of California "
    "San Diego. The All_Beauty category was selected because it contains "
    "beauty product customer reviews and ratings."
)

add_table(
    ["Data Source", "Purpose", "Accessibility"],
    [
        [
            "UCSD McAuley Lab – Amazon Reviews 2023",
            "Primary source for beauty product reviews and ratings",
            "Public dataset download"
        ],
        [
            "Open Beauty Facts",
            "Additional cosmetic product information",
            "Open database and API"
        ],
        [
            "Kaggle",
            "Alternative beauty and cosmetics datasets",
            "Public datasets; access conditions vary"
        ],
        [
            "FDA Cosmetics",
            "Regulatory and cosmetic product information",
            "Public information"
        ],
        [
            "data.gov.in",
            "Potential supporting Indian public datasets",
            "Public portal; dataset availability varies"
        ]
    ]
)

paragraph("Important source links:")

for link in [
    "UCSD Dataset: https://mcauleylab.ucsd.edu/public_datasets/data/datasets.html",
    "Open Beauty Facts: https://world.openbeautyfacts.org/",
    "Open Beauty Facts Documentation: https://openbeautyfacts.github.io/documentation/",
    "Kaggle: https://www.kaggle.com/datasets",
    "FDA Cosmetics: https://www.fda.gov/cosmetics/registration-listing-cosmetic-product-facilities-and-products",
    "Data.gov.in: https://www.data.gov.in/"
]:
    doc.add_paragraph(link, style="List Bullet")


# 4. Data Sourcing Strategy
heading("4. Data Sourcing Strategy")

paragraph(
    "The All_Beauty review dataset was downloaded in compressed JSONL "
    "format. The first 20,000 records were selected for this initial "
    "analysis. Python was used to read the compressed file, extract "
    "relevant fields and convert the records into CSV format."
)

paragraph(
    "The selected fields include product ID, parent product ID, user ID, "
    "rating, review title, review text, review date, helpful votes and "
    "verified purchase status."
)

add_table(
    ["Field", "Description"],
    [
        ["product_id", "Unique product identifier"],
        ["parent_product_id", "Parent product identifier"],
        ["user_id", "Customer identifier"],
        ["rating", "Customer rating from 1 to 5"],
        ["review_title", "Title of customer review"],
        ["review_text", "Written customer feedback"],
        ["review_date", "Review timestamp"],
        ["helpful_votes", "Number of helpful votes"],
        ["verified_purchase", "Indicates verified purchase status"]
    ]
)


# 5. Data Quality Assessment
heading("5. Data Quality Assessment")

quality_file = "Analysis_Results/data_quality_report.txt"

paragraph(
    "A data quality assessment was performed to identify missing values, "
    "duplicate records, invalid ratings and empty review text."
)

if os.path.exists(quality_file):
    with open(quality_file, "r", encoding="utf-8") as f:
        quality_text = f.read()

    for line in quality_text.splitlines():
        if line.strip():
            doc.add_paragraph(line)

paragraph(
    "The initial quality assessment identified 20,000 records and "
    "9 columns. The original dataset contained 36 exact duplicate "
    "records, 3 missing review titles and 2 missing review texts. "
    "No invalid ratings outside the 1–5 range were identified."
)


# 6. Data Cleaning
heading("6. Data Cleaning and Preprocessing")

paragraph(
    "The dataset was cleaned using Python and Pandas. Exact duplicate "
    "records were removed. Rows with missing or empty review text were "
    "excluded. Missing review titles were replaced with 'No Title'. "
    "Review text was converted to lowercase and extra spaces were removed. "
    "Only ratings between 1 and 5 were retained."
)

paragraph(
    "The cleaned dataset was saved as "
    "'cleaned_beauty_reviews.csv'."
)

add_table(
    ["Preprocessing Step", "Purpose"],
    [
        ["Duplicate removal", "Avoid repeated records"],
        ["Missing review removal", "Keep usable customer feedback"],
        ["Missing title replacement", "Handle incomplete titles"],
        ["Lowercase conversion", "Standardize review text"],
        ["Whitespace removal", "Improve text consistency"],
        ["Rating validation", "Keep valid ratings from 1 to 5"]
    ]
)


# 7. Descriptive Analysis
heading("7. Initial Exploratory Data Analysis")

total_reviews = len(df)
total_products = df["product_id"].nunique()
total_users = df["user_id"].nunique()
average_rating = df["rating"].mean()
median_rating = df["rating"].median()
std_rating = df["rating"].std()

add_table(
    ["Statistical Measure", "Actual Result"],
    [
        ["Total Cleaned Reviews", total_reviews],
        ["Unique Products", total_products],
        ["Unique Users", total_users],
        ["Average Rating", round(average_rating, 2)],
        ["Median Rating", median_rating],
        ["Standard Deviation", round(std_rating, 2)],
        ["Minimum Rating", df["rating"].min()],
        ["Maximum Rating", df["rating"].max()],
        ["Average Helpful Votes", round(df["helpful_votes"].mean(), 2)]
    ]
)

paragraph(
    "Descriptive statistics were used to understand the distribution "
    "of customer ratings, the number of reviews, product coverage, "
    "user participation and helpful votes."
)

paragraph("Rating distribution:")

rating_counts = df["rating"].value_counts().sort_index()

add_table(
    ["Rating", "Number of Reviews"],
    [[rating, count] for rating, count in rating_counts.items()]
)


# 8. Visualizations
heading("8. Data Visualization")

paragraph(
    "Graphs were created using Matplotlib and Seaborn to understand "
    "the rating distribution, verified purchase patterns, helpful votes "
    "and rating spread."
)

graphs = [
    ("rating_distribution.png", "Figure 1: Beauty Product Rating Distribution"),
    ("rating_percentage.png", "Figure 2: Customer Rating Percentage"),
    ("verified_purchases.png", "Figure 3: Verified vs Non-Verified Purchases"),
    ("helpful_votes.png", "Figure 4: Helpful Votes Distribution"),
    ("rating_boxplot.png", "Figure 5: Customer Rating Boxplot")
]

for filename, caption in graphs:
    add_graph(filename, caption)


# 9. Sentiment Analysis
heading("9. Customer Sentiment Analysis")

paragraph(
    "VADER (Valence Aware Dictionary and sEntiment Reasoner), a "
    "lexicon-based sentiment analysis tool from NLTK, was used to "
    "analyze customer review text. Each review received a compound "
    "sentiment score and was classified as Positive, Negative or Neutral."
)

sentiment_counts = sentiment_df["sentiment"].value_counts()
sentiment_percentages = sentiment_df["sentiment"].value_counts(normalize=True) * 100

add_table(
    ["Sentiment", "Number of Reviews", "Percentage"],
    [
        [
            sentiment,
            count,
            str(round(sentiment_percentages[sentiment], 2)) + "%"
        ]
        for sentiment, count in sentiment_counts.items()
    ]
)

add_graph(
    "sentiment_distribution.png",
    "Figure 6: Customer Sentiment Distribution"
)

add_graph(
    "sentiment_percentage.png",
    "Figure 7: Customer Sentiment Percentage"
)

paragraph(
    "Sentiment classification provides an initial understanding of "
    "customer opinions. However, automated sentiment scores may not "
    "always correctly interpret sarcasm, context or product-specific "
    "expressions."
)


# 10. Statistical Methods
heading("10. Statistical Methods and Analysis Plan")

methods = [
    "Mean: To calculate the average customer rating.",
    "Median: To identify the middle rating value.",
    "Standard Deviation: To measure rating variation.",
    "Frequency Distribution: To count reviews for each rating.",
    "Percentage Analysis: To compare rating and sentiment proportions.",
    "Boxplot: To examine rating spread and possible outliers.",
    "Histogram: To understand the distribution of helpful votes.",
    "Sentiment Analysis: To classify customer opinions."
]

for item in methods:
    doc.add_paragraph(item, style="List Bullet")


# 11. Hypotheses
heading("11. Week 1 Hypotheses Evaluation")

add_table(
    ["Hypothesis", "Evaluation Using Available Data"],
    [
        [
            "H1: Higher ratings are generally associated with positive reviews.",
            "Can be examined by comparing numerical ratings with VADER sentiment labels."
        ],
        [
            "H2: Product price may influence customer satisfaction.",
            "Cannot be tested using the current review CSV because product price is not included. Product metadata is required."
        ],
        [
            "H3: Product quality and effectiveness influence customer reviews.",
            "Can be explored through review text and sentiment, but specific quality factors need further text analysis."
        ],
        [
            "H4: Negative reviews help identify product improvement areas.",
            "Can be explored by studying negative reviews and identifying recurring complaints."
        ]
    ]
)

paragraph(
    "The current analysis provides initial evidence for exploring "
    "the hypotheses. It does not establish causation. Further analysis "
    "and additional product metadata are required for stronger conclusions."
)


# 12. Source Evaluation
heading("12. Data Source Evaluation: Advantages and Limitations")

add_table(
    ["Source", "Advantages", "Limitations"],
    [
        [
            "UCSD Amazon Reviews 2023",
            "Large review dataset with ratings and review text",
            "Selected 20,000 records are only an initial sample; no price in current review CSV"
        ],
        [
            "Open Beauty Facts",
            "Open cosmetic product information and API",
            "Product coverage and completeness may vary"
        ],
        [
            "Kaggle",
            "Many alternative datasets are available",
            "Quality, collection methods and update frequency depend on uploader"
        ],
        [
            "FDA Cosmetics",
            "Official regulatory information",
            "Not a customer review source"
        ],
        [
            "data.gov.in",
            "Government public data portal",
            "Relevant beauty review datasets may not be available"
        ]
    ]
)

paragraph(
    "The UCSD dataset was selected as the primary source because it "
    "directly provides customer reviews and ratings. The other sources "
    "are potential supplementary sources and were not used in the "
    "current CSV analysis."
)


# 13. Limitations
heading("13. Limitations of the Initial Analysis")

limitations = [
    "Only the first 20,000 records were selected from the downloaded review file.",
    "The selected records are not a random sample and may contain ordering bias.",
    "Results should not be generalized to all Amazon beauty customers.",
    "The current review CSV does not contain product prices or complete product metadata.",
    "VADER is a rule-based sentiment tool and may misclassify some reviews.",
    "Additional analysis is needed to identify detailed product quality factors."
]

for item in limitations:
    doc.add_paragraph(item, style="List Bullet")


# 14. Future Scope
heading("14. Future Scope")

future = [
    "Use a random sample or the complete dataset for broader analysis.",
    "Collect product metadata such as price, brand and category.",
    "Perform detailed keyword and topic analysis on negative reviews.",
    "Compare ratings with sentiment classifications.",
    "Develop a machine learning model for customer review classification.",
    "Build an interactive dashboard for beauty product review insights."
]

for item in future:
    doc.add_paragraph(item, style="List Bullet")


# 15. Conclusion
heading("15. Conclusion")

paragraph(
    "In Week 2, a public beauty product review dataset was identified, "
    "downloaded and converted into CSV format. Data quality assessment, "
    "data cleaning, descriptive statistical analysis, visualization "
    "and sentiment analysis were completed using Python."
)

paragraph(
    "The work provides a structured foundation for understanding "
    "customer ratings and opinions about beauty products. The results "
    "will support further exploratory analysis and future development "
    "of the project."
)


# 16. References
heading("16. References")

references = [
    "McAuley Lab, Amazon Reviews 2023: https://mcauleylab.ucsd.edu/public_datasets/data/datasets.html",
    "Open Beauty Facts: https://world.openbeautyfacts.org/",
    "Open Beauty Facts Documentation: https://openbeautyfacts.github.io/documentation/",
    "Kaggle Datasets: https://www.kaggle.com/datasets",
    "U.S. FDA Cosmetics: https://www.fda.gov/cosmetics/registration-listing-cosmetic-product-facilities-and-products",
    "Government of India Open Data Portal: https://www.data.gov.in/",
    "NLTK Documentation: https://www.nltk.org/"
]

for ref in references:
    doc.add_paragraph(ref, style="List Bullet")


# Save document
output_file = "Documentation/Week_2_Final_Report.docx"
doc.save(output_file)

print("\n" + "=" * 55)
print("WEEK 2 REPORT CREATED SUCCESSFULLY!")
print("=" * 55)
print("File:", output_file)
print("Total Cleaned Reviews:", total_reviews)
print("Total Products:", total_products)
print("Total Users:", total_users)
print("\nYour Week 2 Documentation is Ready!")