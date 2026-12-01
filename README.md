# Customer Churn Analysis & Retention Dashboard

## Project Overview
Customer churn is a major challenge for subscription-based businesses. This project analyses customer data to identify churn patterns, understand customer behaviour, and discover factors associated with customer attrition.

Using Python, SQL, MySQL, and Power BI, this project transforms customer data into meaningful business insights.

## Project Objectives
- Analyse customer churn and retention rates.
- Identify customer segments with high churn rates.
- Analyse churn across contract types and payment methods.
- Understand the relationship between tenure and customer churn.
- Examine service-related factors associated with churn.
- Build interactive Power BI dashboards.
- Provide actionable business recommendations.

## Tools & Technologies
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- MySQL
- SQL
- Power BI
- GitHub

## Dataset
**IBM Telco Customer Churn Dataset**

- Total records: 7,043 customers
- Total columns: 21
- Target variable: `Churn`

The dataset contains customer demographics, services, contract details, payment methods, tenure, and billing information.

## Project Workflow

### 1. Data Understanding
- Explored dataset structure and columns.
- Checked data types and missing values.
- Identified duplicate records.

### 2. Data Cleaning Using Python
- Converted `TotalCharges` into numeric format.
- Identified 11 missing values associated with zero-tenure customers.
- Replaced those missing values with 0.
- Validated the cleaned dataset.

### 3. Exploratory Data Analysis (EDA)
Analysed:
- Overall churn distribution.
- Churn by contract type.
- Churn by payment method.
- Churn by tenure.
- Churn by internet service.
- Churn by monthly charges.
- Churn by senior citizen status.
- Churn by technical support.
- Monthly charges by churn status.
- Churn by online security availability.

### 4. SQL Analysis Using MySQL
Performed SQL analysis to identify:
- Overall churn distribution.
- Contract-wise churn.
- Payment method-wise churn.
- Tenure-based churn.
- Internet service-wise churn.
- Monthly charge groups.
- Senior citizen churn patterns.
- Technical support and online security patterns.
- Monthly charges associated with churned customers.
- Overall retention rate.

### 5. Power BI Dashboard
Created a multi-page dashboard with KPI cards and visualizations to present customer churn and retention insights.

## Key Business Metrics

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Retained Customers | 5,174 |
| Churn Rate | 26.54% |
| Retention Rate | 73.46% |
| Average Monthly Charges | $64.76 |

## Key Findings
- Month-to-month contract customers have a higher churn rate than customers with longer
