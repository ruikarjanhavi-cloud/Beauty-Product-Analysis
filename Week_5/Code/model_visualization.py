
import pandas as pd
import matplotlib.pyplot as plt
import joblib
import os

print("=" * 55)
print("       MODEL PERFORMANCE VISUALIZATION")
print("=" * 55)

# Create Visualization Folder
os.makedirs("Week_5/Visualizations", exist_ok=True)

# 1. Load Model Comparison
results = pd.read_csv(
    "Week_5/Results/model_comparison.csv"
)

# 2. Model Comparison Graph
plt.figure(figsize=(9, 5))

plt.bar(
    results['Model'],
    results['RMSE']
)

plt.title("Model Comparison - RMSE")
plt.xlabel("Machine Learning Models")
plt.ylabel("RMSE")
plt.tight_layout()

plt.savefig(
    "Week_5/Visualizations/model_comparison.png"
)

plt.close()

print("1. Model Comparison Graph Created!")

# 3. Actual vs Predicted Graph
predictions = pd.read_csv(
    "Week_5/Results/predictions.csv"
)

plt.figure(figsize=(8, 6))

plt.scatter(
    predictions['Actual_Rating'],
    predictions['Predicted_Rating'],
    alpha=0.4
)

plt.xlabel("Actual Rating")
plt.ylabel("Predicted Rating")
plt.title("Actual vs Predicted Ratings")

plt.tight_layout()

plt.savefig(
    "Week_5/Visualizations/actual_vs_predicted.png"
)

plt.close()

print("2. Actual vs Predicted Graph Created!")

# 4. Feature Importance / Coefficients
model = joblib.load(
    "Week_5/Results/best_beauty_model.pkl"
)

features = [
    'review_length',
    'title_length',
    'helpful_votes',
    'verified_purchase',
    'review_month',
    'review_dayofweek'
]

final_model = model.named_steps['model']

importance = final_model.coef_

importance_df = pd.DataFrame({
    'Feature': features,
    'Importance': importance
})

importance_df = importance_df.sort_values(
    by='Importance',
    key=abs,
    ascending=True
)

plt.figure(figsize=(9, 5))

plt.barh(
    importance_df['Feature'],
    importance_df['Importance']
)

plt.title("Linear Regression - Feature Coefficients")
plt.xlabel("Coefficient Value")
plt.ylabel("Features")

plt.tight_layout()

plt.savefig(
    "Week_5/Visualizations/feature_importance.png"
)

plt.close()

print("3. Feature Coefficients Graph Created!")

print("\nAll Visualizations Saved Successfully!")

print("\nGenerated Files:")
print("1. model_comparison.png")
print("2. actual_vs_predicted.png")
print("3. feature_importance.png")

print("\nModel Visualization Completed!")
print("=" * 55)
