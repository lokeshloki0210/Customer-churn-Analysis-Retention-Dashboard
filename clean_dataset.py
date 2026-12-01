
import pandas as pd
from pathlib import Path

# Get project directory
project_dir = Path(__file__).resolve().parent.parent

# Load original dataset
file_path = project_dir / "Dataset" / "Telco-Customer-Churn.csv"
df = pd.read_csv(file_path)

print("========== DATA CLEANING ==========")

# 1. Convert blank values into missing values
df = df.replace(r"^\s*$", pd.NA, regex=True)

# 2. Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# 3. Check missing values before cleaning
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# 4. Verify missing TotalCharges records have zero tenure
missing_mask = df["TotalCharges"].isnull()

if not (df.loc[missing_mask, "tenure"] == 0).all():
    raise ValueError(
        "Unexpected missing TotalCharges records. "
        "Review them before replacing values."
    )

# 5. Replace missing TotalCharges with zero
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# 6. Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
print(
    "Duplicate customer IDs:",
    df["customerID"].duplicated().sum()
)

# 7. Verify missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 8. Save cleaned dataset
output_path = project_dir / "Dataset" / "cleaned_telco_churn.csv"
df.to_csv(output_path, index=False)

print("\nCleaned dataset shape:", df.shape)
print("\nCleaned dataset saved successfully!")
print(output_path)

print("\n========== CLEANING COMPLETED ==========")
