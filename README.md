
# Bluestock Fintech - Mutual Fund Analytics

## Project Overview

This project focuses on analysing mutual fund data to understand fund performance, investment patterns and risk.

The main aim is to make mutual fund information easier to understand through data analysis, SQL queries, Python visualisations and an interactive Power BI dashboard.

The project covers data cleaning, exploratory data analysis, performance calculations, risk analysis and investor insights.

## Project Objectives

- Analyse mutual fund NAV data and investor transactions.
- Understand investment patterns across different investor groups.
- Calculate fund performance and risk metrics.
- Study historical risk using VaR and CVaR.
- Explore investor transaction activity through cohort analysis.
- Build a simple fund ranking and recommendation model.
- Present the findings through an interactive Power BI dashboard.

## Data Sources

The project uses the following datasets:

- Fund Master – contains mutual fund details and categories.
- NAV History – contains historical Net Asset Values of mutual funds.
- Investor Transactions – contains investor transaction details.
- Benchmark Indices – contains market index data used for performance comparison.

The datasets were provided for the Bluestock Fintech project. Additional NAV data was also fetched using the MFAPI.

## Technologies Used

- Python – data processing, cleaning and analysis.
- Pandas and NumPy – data manipulation and calculations.
- Matplotlib and Seaborn – data visualisation.
- SQLite – storing and querying structured data.
- SQL – analysing investor transactions and fund data.
- Jupyter Notebook – exploratory and advanced analysis.
- Power BI – interactive dashboard development.
- Git and GitHub – version control and project management.

## Project Structure

```text
bluestock_mf_capstone/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── db/
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_performance_analytics.ipynb
│   └── 03_advanced_analytics.ipynb
│
├── scripts/
│   ├── check_database.py
│   ├── data_cleaning.py
│   ├── data_ingestion.py
│   ├── live_nav_fetch.py
│   ├── load_database.py
│   └── run_sql.py
│
├── sql/
│
├── dashboard/
│   └── mutual_fund_analytics_dashboard.pbix
│
├── reports/
│   ├── final_project_report.md
│   └── final_project_report.pdf
│
├── README.md
└── .gitignore
```

## Analysis Performed

### 1. Data Cleaning and ETL

- Loaded the provided CSV datasets.
- Handled missing and duplicate records.
- Converted columns into appropriate data types.
- Removed invalid NAV values.
- Stored the cleaned data in an SQLite database.

### 2. Exploratory Data Analysis

- Analysed transaction amounts and transaction types.
- Studied investor age groups and gender distribution.
- Compared investment activity across city tiers.
- Identified unusually high transaction amounts.

### 3. Mutual Fund Performance Analysis

The following metrics were calculated:

- CAGR
- Annualised Volatility
- Sharpe Ratio
- Sortino Ratio
- Alpha
- Beta

### 4. Advanced Analytics

- Historical Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Investor cohort activity analysis.
- Fund ranking based on selected performance and risk factors.

## Power BI Dashboard

An interactive Power BI dashboard was created with four pages:

1. Executive Overview – provides a summary of transactions and investment activity.
2. Fund Performance – compares mutual funds using performance metrics.
3. Risk and Returns Analysis – explores the relationship between risk and returns.
4. Investor Insights – presents investor patterns across different categories.

The dashboard is available in the `dashboard` folder.

## Key Findings

- The dataset contains 32,778 investor transaction records.
- A total of 5,000 unique investors were identified.
- SIP transactions formed the largest transaction category.
- The average transaction amount was approximately ₹1,07,437.
- The average annualised fund return in the analysed scorecard was 16.72%.
- Historical risk and investor activity were further explored using advanced analytics.

## Limitations

- The analysis depends on the available historical data.
- NIFTY50 was used as a common preliminary benchmark for fund comparisons.
- Cohort analysis tracks monthly transaction activity and does not represent strict investor retention.
- Fund rankings are based on selected metrics and should not be treated as personalised investment advice.

## Future Scope

- Include more mutual fund schemes and longer historical data.
- Use category-specific benchmarks for better comparisons.
- Improve the recommendation model with additional investor preferences.
- Automate data updates and dashboard refreshes.
- Explore more advanced predictive analytics.

## How to Run the Project

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install the required Python libraries.
5. Place the required source datasets inside `data/raw/`.
6. Run the data ingestion, cleaning and database scripts as required.
7. Open the Jupyter notebooks to explore the analysis.
8. Open the `.pbix` file in Power BI Desktop to view the dashboard.

## Conclusion

This project brings together data engineering, SQL, Python analytics and Power BI to study mutual fund performance and investor behaviour.

It helped in understanding how raw financial data can be processed and converted into useful insights through different data analysis techniques.
