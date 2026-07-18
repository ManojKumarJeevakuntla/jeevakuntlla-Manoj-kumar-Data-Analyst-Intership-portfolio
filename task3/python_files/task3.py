import matplotlib.pyplot as plt
import seaborn as sns

def dashboard_summary(df):
    region_summary = df.groupby('Region')[['Amount', 'Profit']].sum().reset_index()
    plt.figure(figsize=(8,5))
    sns.barplot(x='Region', y='Profit', data=region_summary, palette='flare')
    plt.title('Dashboard Summary: Profit by Region')
    plt.savefig('charts/dashboard_summary.png')
    plt.show()
if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv("datasets/transactions_cleaned.csv")  # adjust path if needed
    dashboard_summary(df)
