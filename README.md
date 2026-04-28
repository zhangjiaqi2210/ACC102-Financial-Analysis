# ACC102 Financial Ratio Data Product

## 1. Problem and User

This project asks: **which selected US technology company shows stronger recent profitability and asset efficiency?**

The intended user is a beginner business, accounting, or finance student who wants a quick, reproducible way to compare Apple, Microsoft, and NVIDIA using official financial statement data.

## 2. Data

The dataset is built from the **SEC Company Facts API** for:

- Apple Inc. (`AAPL`, CIK `0000320193`)
- Microsoft Corporation (`MSFT`, CIK `0000789019`)
- NVIDIA Corporation (`NVDA`, CIK `0001045810`)

The local dataset is stored in `data/sec_company_financials.csv`. It was accessed on **24 April 2026** and includes recent annual values for revenue, net income, total assets, and stockholders' equity. The SEC API source URL is stored in the dataset for each company.

## 3. Methods

The Python workflow in `hwacc102.py`:

1. Downloads or loads annual company financial data.
2. Selects useful US-GAAP concepts from the SEC Company Facts API.
3. Cleans the data into a consistent table by company and fiscal period.
4. Calculates profit margin, return on equity, return on assets, asset turnover, revenue growth, and net income growth.
5. Exports a results CSV, summary text report, and charts.

## 4. Key Findings

- NVIDIA has the strongest latest profit margin and ROA in the sample, reflecting rapid AI-related growth in recent fiscal periods.
- Apple has the highest latest ROE, but this is partly affected by its relatively small equity base, so ROE should not be interpreted alone.
- Microsoft shows stable profitability and steady revenue growth, with lower ROE and ROA than the other two companies in the latest comparison.

## 5. How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the analysis from the project folder:

```bash
python hwacc102.py
```

This uses the local CSV dataset and produces:

- `outputs/financial_ratio_results.csv`
- `outputs/analysis_summary.txt`
- `figures/latest_ratio_comparison.png`
- `figures/revenue_net_income_trends.png`

To refresh the dataset from SEC:

```bash
python hwacc102.py --refresh --user-agent "ACC102 student your-email@example.com"
```

For normal marking, the local CSV is already included so the project can run without downloading new data.

## 6. Product and Demo

Recommended track: **Track 2 - GitHub Data Analysis Project**.

Before submission, add the final GitHub repository link and Mediasite demo video link here.

## 7. Limitations and Next Steps

The analysis compares only three US technology companies, so it should not be treated as investment advice. The companies also have different fiscal year-end dates, which makes period-by-period comparison imperfect. A future version could include more companies, industry averages, cash-flow ratios, valuation ratios, or an interactive dashboard.
