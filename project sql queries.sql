CREATE DATABASE customer_churn_analytics;

USE customer_churn_analytics;

SHOW DATABASES;

USE customer_churn_analytics;

CREATE TABLE customers (
    customerID VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10),
    SeniorCitizen TINYINT,
    Partner VARCHAR(5),
    Dependents VARCHAR(5),
    tenure INT,
    PhoneService VARCHAR(5),
    MultipleLines VARCHAR(20),
    InternetService VARCHAR(20),
    OnlineSecurity VARCHAR(20),
    OnlineBackup VARCHAR(20),
    DeviceProtection VARCHAR(20),
    TechSupport VARCHAR(20),
    StreamingTV VARCHAR(20),
    StreamingMovies VARCHAR(20),
    Contract VARCHAR(30),
    PaperlessBilling VARCHAR(5),
    PaymentMethod VARCHAR(40),
    MonthlyCharges DECIMAL(10,2),
    TotalCharges DECIMAL(10,2),
    Churn VARCHAR(5)
);

DESCRIBE customers;

USE customer_churn_analytics;

SELECT COUNT(*) AS total_customers
FROM customers;

select * from customers limit 10;

SELECT
    COUNT(*) AS total_customers,
    SUM(TotalCharges IS NULL) AS missing_total_charges,
    SUM(customerID IS NULL) AS missing_customer_ids
FROM customers;

SELECT
    Churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Churn;

SELECT
    COUNT(*) AS total_customers,
    SUM(Churn = 'Yes') AS churned_customers,
    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*), 2
    ) AS churn_rate_percentage
FROM customers;

-- Analysis 1: Overall Customer Churn Distribution

SELECT
    Churn,
    COUNT(*) AS customer_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM customers),
        2
    ) AS percentage
FROM customers
GROUP BY Churn
ORDER BY customer_count DESC;


-- Analysis 2: Customer Churn by Contract Type

SELECT
    Contract,
    COUNT(*) AS total_customers,
    SUM(Churn = 'Yes') AS churned_customers,
    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers
GROUP BY Contract
ORDER BY churn_rate_percentage DESC;


-- Analysis 3: Customer Churn by Payment Method

SELECT
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(Churn = 'Yes') AS churned_customers,
    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_percentage DESC;


-- Analysis 4: Customer Churn by Tenure Group

SELECT
    CASE
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '49-72 Months'
    END AS tenure_group,

    COUNT(*) AS total_customers,

    SUM(Churn = 'Yes') AS churned_customers,

    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage

FROM customers
GROUP BY tenure_group
ORDER BY MIN(tenure);


-- Analysis 5: Customer Churn by Internet Service

SELECT
    InternetService,
    COUNT(*) AS total_customers,
    SUM(Churn = 'Yes') AS churned_customers,
    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers
GROUP BY InternetService
ORDER BY churn_rate_percentage DESC;



-- Analysis 6: Customer Churn by Monthly Charges

SELECT
    CASE
        WHEN MonthlyCharges < 35 THEN 'Low Charges'
        WHEN MonthlyCharges < 70 THEN 'Medium Charges'
        WHEN MonthlyCharges < 100 THEN 'High Charges'
        ELSE 'Very High Charges'
    END AS charge_group,

    COUNT(*) AS total_customers,

    SUM(Churn = 'Yes') AS churned_customers,

    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage

FROM customers
GROUP BY charge_group
ORDER BY MIN(MonthlyCharges);


-- Analysis 7: Customer Churn by Senior Citizen Status

SELECT
    CASE
        WHEN SeniorCitizen = 1 THEN 'Senior Citizen'
        ELSE 'Non-Senior Citizen'
    END AS customer_group,

    COUNT(*) AS total_customers,

    SUM(Churn = 'Yes') AS churned_customers,

    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage

FROM customers
GROUP BY SeniorCitizen
ORDER BY churn_rate_percentage DESC;



-- Analysis 8: Customer Churn by Technical Support

SELECT
    TechSupport,
    COUNT(*) AS total_customers,
    SUM(Churn = 'Yes') AS churned_customers,
    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers
GROUP BY TechSupport
ORDER BY churn_rate_percentage DESC;


-- Analysis 9: Revenue Impact of Customer Churn

SELECT
    Churn,
    COUNT(*) AS customer_count,
    ROUND(SUM(MonthlyCharges), 2) AS total_monthly_revenue,
    ROUND(AVG(MonthlyCharges), 2) AS average_monthly_charge
FROM customers
GROUP BY Churn
ORDER BY total_monthly_revenue DESC;


-- Analysis 10: Overall Customer Retention Analysis

SELECT
    COUNT(*) AS total_customers,

    SUM(Churn = 'No') AS retained_customers,

    SUM(Churn = 'Yes') AS churned_customers,

    ROUND(
        SUM(Churn = 'No') * 100.0 / COUNT(*),
        2
    ) AS retention_rate_percentage,

    ROUND(
        SUM(Churn = 'Yes') * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage

FROM customers;
