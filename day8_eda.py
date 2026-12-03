import pandas as pd
from sklearn.datasets import load_iris

# Load dataset
iris = load_iris()

# Convert into DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

df["species"] = iris.target

# Display dataset
print("FIRST 5 ROWS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN INFORMATION:")
print(df.info())

print("\nSTATISTICAL SUMMARY:")
print(df.describe())

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nSPECIES COUNT:")
print(df["species"].value_counts())

import matplotlib.pyplot as plt
import seaborn as sns

# 1. Line Plot
plt.figure(figsize=(8, 5))
plt.plot(df["sepal length (cm)"])
plt.title("Sepal Length Line Plot")
plt.xlabel("Index")
plt.ylabel("Sepal Length")
plt.show()

# 2. Bar Chart
plt.figure(figsize=(8, 5))
df["species"].value_counts().sort_index().plot(kind="bar")
plt.title("Species Count")
plt.xlabel("Species")
plt.ylabel("Count")
plt.show()

# 3. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["petal length (cm)"], bins=15)
plt.title("Petal Length Distribution")
plt.xlabel("Petal Length")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="petal length (cm)",
    y="petal width (cm)",
    hue="species"
)
plt.title("Petal Length vs Petal Width")
plt.show()

# Correlation Analysis
correlation = df.corr(numeric_only=True)

print("\nCORRELATION MATRIX:")
print(correlation)

# Correlation Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")
plt.show()

# Outlier Detection using IQR

columns = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
]

for column in columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Number of Outliers:", len(outliers))

# Boxplot
plt.figure(figsize=(10, 6))
sns.boxplot(data=df[columns])
plt.title("Outlier Detection using Boxplot")
plt.xticks(rotation=20)
plt.show()

# Convert species numbers into category names
species_names = {
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
}

df["species_name"] = df["species"].map(species_names)

print("\nFEATURE TYPES:")
print(df.dtypes)

print("\nSPECIES NAMES:")
print(df["species_name"].value_counts())

# One-Hot Encoding
encoded_df = pd.get_dummies(
    df,
    columns=["species_name"],
    dtype=int
)

print("\nONE-HOT ENCODED DATA:")
print(encoded_df.head())

from sklearn.preprocessing import StandardScaler

features = [
    "sepal length (cm)",
    "sepal width (cm)",
    "petal length (cm)",
    "petal width (cm)"
]

scaler = StandardScaler()

scaled_data = scaler.fit_transform(df[features])

scaled_df = pd.DataFrame(
    scaled_data,
    columns=features
)

print("\nSCALED FEATURES:")
print(scaled_df.head())

print("\n========== EDA CONCLUSION ==========")

print("1. Dataset contains 150 records.")
print("2. No missing values found.")
print("3. Dataset contains 3 flower species.")
print("4. Four outliers found in sepal width.")
print("5. Petal length and petal width are strongly correlated.")
print("6. One-hot encoding completed.")
print("7. Feature scaling completed.")

print("\nEDA COMPLETED SUCCESSFULLY!")