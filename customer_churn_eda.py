
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Get project directory
project_dir = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = project_dir / "Dataset" / "cleaned_telco_churn.csv"
df = pd.read_csv(file_path)

# Basic dataset information
print("========== CUSTOMER CHURN EDA ==========")

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

print("\nChurn Distribution:")
print(df["Churn"].value_counts())

print("\nChurn Percentage:")
print(
    df["Churn"].value_counts(normalize=True).mul(100).round(2)
)

print("\n========== EDA COMPLETED ==========")



# Visualisation 1: Customer Churn Distribution

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(
    churn_counts.index,
    churn_counts.values
)

plt.title("Customer Churn Distribution")
plt.xlabel("Customer Churn")
plt.ylabel("Number of Customers")

for i, value in enumerate(churn_counts.values):
    plt.text(i, value + 50, str(value), ha="center")

plt.tight_layout()
plt.show()


# Visualisation 2: Churn by Contract Type

contract_churn = pd.crosstab(
    df["Contract"],
    df["Churn"]
)

contract_churn.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()


# Visualisation 3: Churn by Payment Method

payment_churn = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"]
)

payment_churn.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20, ha="right")
plt.legend(title="Churn")
plt.tight_layout()
plt.show()


# Visualisation 4: Customer Churn by Tenure

df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

tenure_churn = pd.crosstab(
    df["TenureGroup"],
    df["Churn"]
)

tenure_churn.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Customer Churn by Tenure")
plt.xlabel("Customer Tenure")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()



# Visualisation 5: Customer Churn by Internet Service

internet_churn = pd.crosstab(
    df["InternetService"],
    df["Churn"]
)

internet_churn.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Customer Churn by Internet Service Type")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()



# Visualisation 6: Customer Churn by Monthly Charges

df["ChargeGroup"] = pd.cut(
    df["MonthlyCharges"],
    bins=[0, 35, 70, 100, float("inf")],
    labels=[
        "Low Charges",
        "Medium Charges",
        "High Charges",
        "Very High Charges"
    ],
    right=False
)

charge_churn = pd.crosstab(
    df["ChargeGroup"],
    df["Churn"]
)

charge_churn.plot(
    kind="bar",
    figsize=(10, 6)
)

plt.title("Customer Churn by Monthly Charges")
plt.xlabel("Monthly Charge Group")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()



# Visualisation 7: Customer Churn by Senior Citizen Status

df["CustomerGroup"] = df["SeniorCitizen"].map({
    0: "Non-Senior Citizen",
    1: "Senior Citizen"
})

senior_churn = pd.crosstab(
    df["CustomerGroup"],
    df["Churn"]
)

senior_churn.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Customer Churn by Senior Citizen Status")
plt.xlabel("Customer Group")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()



# Visualisation 8: Customer Churn by Technical Support

support_churn = pd.crosstab(
    df["TechSupport"],
    df["Churn"]
)

support_churn.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Customer Churn by Technical Support")
plt.xlabel("Technical Support")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.legend(title="Churn")
plt.tight_layout()
plt.show()



# Visualisation 9: Revenue Impact of Customer Churn

revenue_impact = df.groupby("Churn")["MonthlyCharges"].sum()

plt.figure(figsize=(8, 5))

plt.bar(
    revenue_impact.index,
    revenue_impact.values
)

plt.title("Monthly Charges by Customer Churn Status")
plt.xlabel("Customer Churn")
plt.ylabel("Total Monthly Charges ($)")

for i, value in enumerate(revenue_impact.values):
    plt.text(i, value + 1000, f"${value:,.2f}", ha="center")

plt.tight_layout()
plt.show()



# Visualisation 10: Customer Retention vs Churn Rate

retention_counts = df["Churn"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    retention_counts,
    labels=retention_counts.index,
    autopct="%1.2f%%",
    startangle=90,
    explode=(0, 0.1)
)

plt.title("Customer Retention vs Churn Rate")
plt.tight_layout()
plt.show()
