import pandas as pd

def define_kpis():
    # Load cleaned dataset
    df = pd.read_csv('datasets/transactions_cleaned.csv')

    # Define KPIs
    df['AvgOrderValue'] = df['Amount'] / df['Quantity']
    kpis = {
        'Total Revenue': df['Amount'].sum(),
        'Average Order Value': df['AvgOrderValue'].mean(),
        'Total Transactions': len(df),
        'Unique Customers': df['CustomerID'].nunique()
    }

    # Print KPI summary
    print("📊 KPIs Defined:")
    for k, v in kpis.items():
        print(f"{k}: {v:.2f}")

    return df, kpis

# Run directly
if __name__ == "__main__":
    define_kpis()

