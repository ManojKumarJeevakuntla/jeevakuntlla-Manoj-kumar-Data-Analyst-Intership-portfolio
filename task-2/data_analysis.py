# data_analysis.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load Data
try:
    data = pd.read_csv("project.csv")  # Replace with your dataset path
    print("✅ Data Loaded Successfully\n")
    print(data.head())
except FileNotFoundError:
    print("❌ Error: 'project.csv' not found. Please check the file path.")
    exit()

# Step 2: Descriptive Statistics & Univariate Analysis
print("\n📊 Summary Statistics:")
print(data.describe(include='all'))

# Numerical distributions
num_cols = data.select_dtypes(include=['int64', 'float64']).columns
if len(num_cols) > 0:
    for col in num_cols:
        plt.figure(figsize=(6, 4))
        sns.histplot(data[col], kde=True, color='skyblue')
        plt.title(f"Distribution of {col}")
        plt.tight_layout()
        plt.show()
else:
    print("⚠️ No numerical columns found for histogram plotting.")

# Step 3: SQL-like Business Questions (using pandas)
if 'Product' in data.columns and 'Revenue' in data.columns:
    top_products = (
        data.groupby('Product')['Revenue']
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )
    print("\n💰 Top 5 Products by Revenue:")
    print(top_products)

    plt.figure(figsize=(6, 4))
    sns.barplot(x=top_products.index, y=top_products.values, palette='viridis')
    plt.title("Top 5 Products by Revenue")
    plt.xlabel("Product")
    plt.ylabel("Total Revenue")
    plt.tight_layout()
    plt.show()
else:
    print("⚠️ Columns 'Product' or 'Revenue' not found for business query.")

# Step 4: Multivariate Analysis & Correlation
if len(num_cols) > 1:
    plt.figure(figsize=(8, 6))
    sns.heatmap(data[num_cols].corr(), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()

    sns.pairplot(data[num_cols])
    plt.suptitle("Pair Plot of Numerical Features", y=1.02)
    plt.show
