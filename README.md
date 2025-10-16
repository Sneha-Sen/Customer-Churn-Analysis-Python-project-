# Customer Churn Analysis

I explored a telco customer churn dataset to understand which factors relate to churn and visualized key patterns. This is an exploratory data analysis (EDA) project using pandas and seaborn.

## What I did
- Loaded and cleaned the dataset (`Customer Churn.csv`).
- Converted `TotalCharges` to numeric (replaced blank values with `0` and cast to `float`).
- Converted `SeniorCitizen` from 0/1 to `No`/`Yes` for readability.
- Ran summary statistics and duplicate checks.
- Visualized churn distribution, churn by gender, churn by senior citizen status, contract types, payment methods, and tenure distributions.

## Key findings

- Distribution of churn vs retained customers (counts + percentages).
- No major gender skew in churn.
- Senior citizens show a different churn behavior — worth deeper study.
- Contract type and payment method correlate with churn; monthly contracts often have higher churn.
- Tenure distribution reveals many short-tenure customers (possible churn risk).
