
import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("=" * 60)
print("       BEAUTY PRODUCT ANALYSIS - PREDICTIVE MODELING")
print("=" * 60)

# 1. Load Dataset
data = pd.read_csv(
    "Week_5/Results/beauty_modeling_dataset.csv"
)

print("\nDataset Loaded Successfully!")
print("Total Records:", len(data))

# 2. Select Input Features
features = [
    'review_length',
    'title_length',
    'helpful_votes',
    'verified_purchase',
    'review_month',
    'review_dayofweek'
]

X = data[features].copy()
y = data['rating'].copy()

# Convert Boolean values into integers
X['verified_purchase'] = (
    X['verified_purchase'].astype(int)
)

print("\nInput Features:", features)
print("Target Variable: rating")

# 3. Check Missing Values
print("\nMissing Values Before Imputation:")
print(X.isnull().sum())

print("\nTotal Missing Values:", X.isnull().sum().sum())

# 4. Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# 5. Create Models
models = {

    "Linear Regression": Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler()),
        ('model', LinearRegression())
    ]),

    "Random Forest": Pipeline([
        ('imputer', SimpleImputer(strategy='median')),
        ('model', RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            n_jobs=-1
        ))
    ])
}

results = []
predictions = {}

# 6. Train and Evaluate Models
for name, model in models.items():

    print("\n" + "-" * 50)
    print("Training:", name)

    # Train Model
    model.fit(X_train, y_train)

    # Predict Results
    y_pred = model.predict(X_test)

    # Calculate Evaluation Metrics
    mae = mean_absolute_error(y_test, y_pred)

    rmse = np.sqrt(
        mean_squared_error(y_test, y_pred)
    )

    r2 = r2_score(y_test, y_pred)

    # 5-Fold Cross Validation
    cv_scores = cross_val_score(
        model,
        X_train,
        y_train,
        cv=5,
        scoring='neg_root_mean_squared_error',
        n_jobs=-1
    )

    cv_rmse = -cv_scores.mean()

    print("\nModel Performance:")
    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("R2 Score:", round(r2, 4))
    print("5-Fold CV RMSE:", round(cv_rmse, 4))

    # Store Results
    results.append({
        'Model': name,
        'MAE': mae,
        'RMSE': rmse,
        'R2 Score': r2,
        'CV RMSE': cv_rmse
    })

    predictions[name] = y_pred

# 7. Compare Models
results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by='RMSE'
)

print("\n" + "=" * 60)
print("             MODEL COMPARISON")
print("=" * 60)

print(results_df.to_string(index=False))

# 8. Save Model Comparison
os.makedirs("Week_5/Results", exist_ok=True)

results_df.to_csv(
    "Week_5/Results/model_comparison.csv",
    index=False
)

# 9. Select Best Model
best_model_name = results_df.iloc[0]['Model']

best_model = models[best_model_name]

print("\nBest Performing Model:", best_model_name)

# 10. Save Predictions
best_predictions = predictions[best_model_name]

prediction_df = pd.DataFrame({
    'Actual_Rating': y_test.values,
    'Predicted_Rating': best_predictions
})

prediction_df.to_csv(
    "Week_5/Results/predictions.csv",
    index=False
)

# 11. Save Best Model
joblib.dump(
    best_model,
    "Week_5/Results/best_beauty_model.pkl"
)

# 12. Final Summary
print("\n" + "=" * 60)
print("             FINAL SUMMARY")
print("=" * 60)

print("\nBest Model:", best_model_name)
print("Best RMSE:", round(results_df.iloc[0]['RMSE'], 4))
print("Best R2 Score:", round(results_df.iloc[0]['R2 Score'], 4))

print("\nAll Results Saved Successfully!")

print("\nGenerated Files:")
print("1. model_comparison.csv")
print("2. predictions.csv")
print("3. best_beauty_model.pkl")

print("\nPredictive Modeling Completed Successfully!")
print("=" * 60)
