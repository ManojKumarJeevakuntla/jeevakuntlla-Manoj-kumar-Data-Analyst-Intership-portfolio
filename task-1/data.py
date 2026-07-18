import pandas as pd
import numpy as np
from datetime import datetime


df = pd.read_csv("project.csv")

print("Initial shape:", df.shape)
print("\nPreview of raw data:")
print(df.head())


print("\n--- Data Profiling ---")
print("Missing values per column:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())
print("\nData types:\n", df.dtypes)


df = df.drop_duplicates()
print("\nAfter removing duplicates:", df.shape)


for col in df.select_dtypes(include=[np.number]).columns:
    df[col] = df[col].fillna(df[col].median())


for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].fillna(df[col].mode()[0])


def standardize_date(date_str):
    try:
        return pd.to_datetime(date_str, errors='coerce').strftime('%Y-%m-%d')
    except Exception:
        return None

date_cols = [col for col in df.columns if 'date' in col.lower()]
for col in date_cols:
    df[col] = df[col].apply(standardize_date)


def calculate_age(dob):
    if pd.isna(dob):
        return None
    try:
        dob = pd.to_datetime(dob)
        return datetime.now().year - dob.year
    except Exception:
        return None

if 'Date_of_Birth' in df.columns:
    df['Customer_Age'] = df['Date_of_Birth'].apply(calculate_age)

if 'Purchase_Date' in df.columns:
    df['Purchase_Month'] = pd.to_datetime(df['Purchase_Date']).dt.month
    df['Purchase_Year'] = pd.to_datetime(df['Purchase_Date']).dt.year

for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].str.strip().str.title()


if 'Amount' in df.columns:
    q1 = df['Amount'].quantile(0.25)
    q3 = df['Amount'].quantile(0.75)
    iqr = q3 - q1
    upper_limit = q3 + 1.5 * iqr
    lower_limit = q1 - 1.5 * iqr
    df['Amount'] = np.clip(df['Amount'], lower_limit, upper_limit)

df.to_csv("cleaned_transactions.csv", index=False)
print("\n✅ Cleaning complete! Cleaned dataset saved as cleaned_transactions.csv")


summary = {
    "Rows": len(df),
    "Columns": len(df.columns),
    "Missing Values": int(df.isnull().sum().sum()),
    "Duplicates Removed": int(df.duplicated().sum()),
    "Numeric Columns": list(df.select_dtypes(include=[np.number]).columns),
    "Categorical Columns": list(df.select_dtypes(include=['object']).columns)
}

print("\n--- Summary Report ---")
for k, v in summary.items():
    print(f"{k}: {v}")
