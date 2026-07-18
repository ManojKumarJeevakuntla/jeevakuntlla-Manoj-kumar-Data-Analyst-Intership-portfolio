import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def generate_charts(df):
    # Scatter: Age vs Amount
    plt.figure(figsize=(8,5))
    sns.scatterplot(x='Age', y='Amount', data=df, color='teal')
    plt.title('Scatter: Age vs Amount')
    plt.savefig('charts/scatter_age_amount.png')
    plt.show()

    # Boxplot: Category vs Amount
    plt.figure(figsize=(8,5))
    sns.boxplot(x='Category', y='Amount', data=df, palette='magma')
    plt.title('Boxplot: Category vs Amount')
    plt.savefig('charts/boxplot_category_amount.png')
    plt.show()

    # Region Sales
    plt.figure(figsize=(8,5))
    sns.barplot(x='Region', y='Amount', data=df, palette='viridis')
    plt.title('Region Sales')
    plt.savefig('charts/region_sales.png')
    plt.show()

    # Product Sales
    plt.figure(figsize=(8,5))
    sns.barplot(x='Product', y='Amount', data=df, palette='coolwarm')
    plt.title('Product Sales')
    plt.savefig('charts/product_sales.png')
    plt.show()

    # Category Profit
    plt.figure(figsize=(8,5))
    sns.barplot(x='Category', y='Profit', data=df, palette='crest')
    plt.title('Category Profit')
    plt.savefig('charts/category_profit.png')
    plt.show()

    # Correlation Heatmap (numeric columns only)
    plt.figure(figsize=(8,5))
    numeric_df = df.select_dtypes(include=['number'])
    print("Numeric columns:", numeric_df.columns.tolist())
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.savefig('charts/correlation_heatmap.png')
    plt.show()

    # Pairplot (use Orders instead of Quantity)
    sns.pairplot(df[['Age', 'Amount', 'Profit', 'Orders']], diag_kind='kde')
    plt.savefig('charts/pairplot.png')
    plt.show()

if __name__ == "__main__":
    df = pd.read_csv("datasets/transactions_cleaned.csv")  # adjust path if needed
    generate_charts(df)

