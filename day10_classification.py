import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load Iris dataset
iris = load_iris()

# Convert into DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df["species"] = iris.target

# Display dataset
print("First 5 rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nClass Distribution:")
print(df["species"].value_counts())

# Separate features and target
X = df.drop("species", axis=1)
y = df["species"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("\nTraining data:", X_train.shape)
print("Testing data:", X_test.shape)

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

# Initialize models
models = {
    "Logistic Regression": LogisticRegression(max_iter=200),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

# Train models
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name} trained successfully!")

print("\nAll classification models trained successfully!")

from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

print("\n========== MODEL EVALUATION ==========")

for name, model in models.items():
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average="weighted")
    recall = recall_score(y_test, y_pred, average="weighted")
    f1 = f1_score(y_test, y_pred, average="weighted")

    print(f"\n{name}")
    print("Accuracy :", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall   :", round(recall, 4))
    print("F1 Score :", round(f1, 4))

    import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# Select best model
best_model = models["Logistic Regression"]

# Predict test data
y_pred = best_model.predict(X_test)

# Create confusion matrix
cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

# Display confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names
)

display.plot(cmap="Blues")
plt.title("Logistic Regression - Confusion Matrix")
plt.savefig("day10_confusion_matrix.png")
plt.show()

print("\nConfusion matrix saved successfully!")

from sklearn.model_selection import cross_val_score

print("\n========== CROSS VALIDATION ==========")

for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")

    print(f"\n{name}")
    print("Fold Scores:", scores)
    print("Mean Accuracy:", round(scores.mean(), 4))

    from sklearn.model_selection import GridSearchCV

print("\n========== GRID SEARCH CV ==========")

# Define parameter combinations
param_grid = {
    "C": [0.1, 1, 10, 100],
    "solver": ["lbfgs"],
    "max_iter": [200, 500]
}

# Create GridSearchCV
grid_search = GridSearchCV(
    LogisticRegression(),
    param_grid,
    cv=5,
    scoring="accuracy"
)

# Train and tune the model
grid_search.fit(X_train, y_train)

print("Best Parameters:", grid_search.best_params_)
print("Best CV Accuracy:", round(grid_search.best_score_, 4))

# Best model
tuned_model = grid_search.best_estimator_

print("\nHyperparameter tuning completed!")

print("\n========== DAY 10 CONCLUSION ==========")
print("1. Iris classification dataset loaded.")
print("2. Features and target separated.")
print("3. Logistic Regression, Decision Tree and Random Forest trained.")
print("4. Accuracy, Precision, Recall and F1-score calculated.")
print("5. Confusion matrix generated.")
print("6. 5-fold cross-validation completed.")
print("7. GridSearchCV hyperparameter tuning completed.")
print("8. Logistic Regression achieved the best test accuracy.")

print("\nDAY 10 CLASSIFICATION COMPLETED SUCCESSFULLY!")