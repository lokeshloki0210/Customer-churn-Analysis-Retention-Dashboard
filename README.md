# Customer Churn Analysis & Retention Dashboard

**An End-to-End Data Analytics Project using Python, SQL, MySQL, and Power BI**

## Project Overview

Customer churn is a major challenge for subscription-based businesses. Losing customers can negatively impact revenue and business growth.

This project analyses customer data to identify churn patterns, understand customer behaviour, and discover factors associated with customer attrition.

Using Python, SQL, MySQL, and Power BI, this project transforms customer data into meaningful business insights and supports data-driven customer retention strategies.

## Project Objectives

- Analyse overall customer churn and retention rates.
- Identify customer segments with high churn rates.
- Understand churn patterns across contract types.
- Analyse the impact of payment methods on customer churn.
- Investigate the relationship between customer tenure and churn.
- Examine service-related factors associated with churn.
- Develop interactive Power BI dashboards.
- Provide actionable business recommendations.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management |
| SQL | Business data analysis |
| Power BI | Interactive dashboards |
| GitHub | Project version control |

## Dataset

**Dataset:** IBM Telco Customer Churn

The dataset contains customer information from a telecommunications company.

- Total records: 7,043 customers
- Total columns: 21
- Target variable: `Churn`

The dataset includes:
- Customer demographics
- Customer tenure
- Contract information
- Internet and phone services
- Payment methods
- Monthly charges
- Total charges
- Customer churn status

## Project Workflow

### 1. Data Understanding
- Explored the dataset structure.
- Identified column names and data types.
- Checked missing values.
- Checked duplicate records.

### 2. Data Cleaning Using Python
- Converted `TotalCharges` into numeric format.
- Identified 11 missing values associated with customers having zero tenure.
- Replaced those missing values with 0.
- Validated the cleaned dataset.
- Saved the cleaned dataset separately.

### 3. Exploratory Data Analysis (EDA)

Performed exploratory analysis to understand customer churn patterns.

Analyses included:
- Overall churn distribution.
- Churn by contract type.
- Churn by payment method.
- Churn by tenure groups.
- Churn by internet service.
- Churn by monthly charges.
- Churn by senior citizen status.
- Churn by technical support availability.
- Monthly charges by churn status.
- Churn by online security availability.

### 4. SQL-Based Business Analysis Using MySQL

Performed SQL queries to analyse:

1. Overall customer churn distribution.
2. Churn by contract type.
3. Churn by payment method.
4. Churn by tenure groups.
5. Churn by internet service.
6. Churn by monthly charge groups.
7. Churn by senior citizen status.
8. Churn by technical support.
9. Monthly charges associated with churned customers.
10. Overall customer retention rate.

### 5. Power BI Dashboard Development

Developed interactive dashboards to present customer churn and retention insights using KPI cards, charts, and other visualizations.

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

- Overall customer churn rate is 26.54%.
- Month-to-month contract customers have a significantly higher churn rate than customers with longer contracts.
- Customers with shorter tenure are more likely to leave.
- Electronic check users show a higher churn rate than other payment-method groups.
- Fiber optic customers have a higher churn rate than DSL customers.
- Customers without technical support or online security show different churn patterns from customers who have these services.

## Business Recommendations

- Focus on retaining month-to-month contract customers.
- Improve the onboarding experience for newly acquired customers.
- Investigate customer experience among electronic check users.
- Improve technical support and online security service adoption.
- Introduce targeted retention campaigns for high-churn customer segments.
- Monitor churn patterns regularly to support better business decisions.

---

# Power BI Dashboard

## Page 1 – Customer Overview

![Customer Overview Dashboard](1.png)

## Page 2 – Customer Churn Analysis

![Customer Churn Analysis Dashboard](2.png)

## Page 3 – Customer Behaviour Analysis

![Customer Behaviour Dashboard](3.png)

## Page 4 – Customer Retention Insights

![Customer Retention Dashboard](4.png)

---

## Project Structure

```text
Customer-Churn-Analysis-Retention-Dashboard/
│
├── README.md
├── cleaned_telco_churn.csv
├── clean_dataset.py
├── customer_churn_eda.py
├── data_quality_analysis.py
├── project sql queries.sql
│
├── 1.png
├── 2.png
├── 3.png
└── 4.png
```

## Conclusion

This project demonstrates an end-to-end data analytics workflow, covering data understanding, data cleaning, exploratory data analysis, SQL-based business analysis, and interactive Power BI dashboard development.

The insights help businesses understand customer churn behaviour, identify high-risk customer segments, and develop better customer retention strategies.

**Project Category:** Data Analytics | Customer Behaviour Analysis | Business Intelligence
