
import pandas as pd
from pathlib import Path

# Get project directory
project_dir = Path(__file__).resolve().parent.parent

# Load original dataset
file_path = project_dir / "Dataset" / "cleaned_telco_churn.csv"
df = pd.read_csv(file_path)

# Treat blank and whitespace-only values as missing
df = df.replace(r"^\s*$", pd.NA, regex=True)

print("\n========== DATA QUALITY ANALYSIS ==========")

# 1. Dataset dimensions
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Column names
print("\n2. Column Names:")
print(df.columns.tolist())

# 3. Data types
print("\n3. Data Types:")
print(df.dtypes)

# 4. Missing values
print("\n4. Missing Values:")
print(df.isnull().sum())

# 5. Total missing values
print("\n5. Total Missing Values:")
print(df.isnull().sum().sum())

# 6. Duplicate rows
print("\n6. Duplicate Rows:")
print(df.duplicated().sum())

# 7. Duplicate customer IDs
print("\n7. Duplicate Customer IDs:")
print(df["customerID"].duplicated().sum())

# 8. Numerical summary
print("\n8. Numerical Summary:")
print(df.describe())

# 9. Categorical summary
print("\n9. Categorical Summary:")
print(df.describe(include="object"))

print("\n========== ANALYSIS COMPLETED ==========")



# 10. Inspect records with missing TotalCharges

print("\n10. Records with Missing TotalCharges:")

missing_records = df[df["TotalCharges"].isnull()]

print(
    missing_records[
        ["customerID", "tenure", "MonthlyCharges",
         "TotalCharges", "Churn"]
    ].to_string(index=False)
)

print("\nNumber of affected records:", len(missing_records))

