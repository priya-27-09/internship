import pandas as pd

data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "attendance": [50, 55, 60, 65, 70, 75, 80, 85, 90, 95],
    "previous_marks": [40, 45, 50, 55, 60, 65, 70, 75, 80, 85],
    "final_marks": [35, 40, 48, 52, 60, 65, 72, 78, 85, 92]
}

df = pd.DataFrame(data)

print("STUDENT DATASET:")
print(df)

print("\nDATASET INFORMATION:")
print(df.info())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

# Features (X)
X = df[["study_hours", "attendance", "previous_marks"]]

# Target (y)
y = df["final_marks"]

print("\nFEATURES (X):")
print(X)

print("\nTARGET (y):")
print(y)
from sklearn.model_selection import train_test_split

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTRAINING AND TESTING DATA:")
print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)

print("\nTRAINING DATA:")
print(X_train)

print("\nTESTING DATA:")
print(X_test)

from sklearn.linear_model import LinearRegression

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Predict test data
y_pred = model.predict(X_test)

print("\nLINEAR REGRESSION RESULTS:")
print("Actual Marks:", list(y_test))
print("Predicted Marks:", y_pred)

print("\nMODEL COEFFICIENTS:")
print(model.coef_)

print("\nMODEL INTERCEPT:")
print(model.intercept_)

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
import numpy as np

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\nMODEL EVALUATION:")
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

# Baseline model: predict training mean
baseline_prediction = np.full(
    shape=len(y_test),
    fill_value=y_train.mean()
)

# Calculate baseline metrics
baseline_mae = mean_absolute_error(y_test, baseline_prediction)
baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_prediction)
)
baseline_r2 = r2_score(y_test, baseline_prediction)

print("\nBASELINE MODEL:")
print("Baseline Prediction:", baseline_prediction)
print("Baseline MAE:", baseline_mae)
print("Baseline RMSE:", baseline_rmse)
print("Baseline R2 Score:", baseline_r2)

print("\nMODEL COMPARISON:")
print("Linear Regression MAE:", mae)
print("Baseline MAE:", baseline_mae)
print("Linear Regression RMSE:", rmse)
print("Baseline RMSE:", baseline_rmse)

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))

plt.scatter(
    y_test,
    y_pred,
    color="blue",
    label="Predicted Marks"
)

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linestyle="--",
    label="Perfect Prediction"
)

plt.xlabel("Actual Marks")
plt.ylabel("Predicted Marks")
plt.title("Actual vs Predicted Student Marks")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("day9_actual_vs_predicted.png")
plt.show()

print("Graph saved successfully!")

from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline

# Use study hours as a single feature
X_poly = df[["study_hours"]]
y_poly = df["final_marks"]

# Split data
X_train_poly, X_test_poly, y_train_poly, y_test_poly = train_test_split(
    X_poly, y_poly, test_size=0.2, random_state=42
)

# Create Polynomial Regression model (degree 2)
poly_model = make_pipeline(
    PolynomialFeatures(degree=2),
    LinearRegression()
)

# Train and predict
poly_model.fit(X_train_poly, y_train_poly)
poly_pred = poly_model.predict(X_test_poly)

print("\nPOLYNOMIAL REGRESSION:")
print("Actual Marks:", list(y_test_poly))
print("Predicted Marks:", poly_pred)

print("\n========== DAY 9 CONCLUSION ==========")
print("1. Student marks dataset created.")
print("2. Features and target separated.")
print("3. Train/test split completed.")
print("4. Linear Regression model trained.")
print("5. Evaluation metrics calculated.")
print("6. Baseline comparison completed.")
print("7. Polynomial Regression implemented.")
print("8. Actual vs Predicted graph saved.")
print("\nDAY 9 REGRESSION COMPLETED SUCCESSFULLY!")