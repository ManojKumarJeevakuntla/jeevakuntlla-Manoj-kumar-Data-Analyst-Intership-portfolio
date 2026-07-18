import pandas as pd

def clean_data():
    # Read the raw dataset
    df = pd.read_csv('datasets/sales.csv')

    # Remove missing values
    df.dropna(inplace=True)

    # Keep only positive amounts
    df = df[df['Amount'] > 0]

    # Save cleaned data
    df.to_csv('datasets/transactions_cleaned.csv', index=False)
    print("✅ Cleaned data saved to datasets/transactions_cleaned.csv")

    return df

# Run the function when the script is executed directly
if __name__ == "__main__":
    clean_data()

