import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


def get_financial_data(ticker):
    stock = yf.Ticker(ticker)

    # Get annual financial statements
    income_statement = stock.financials
    balance_sheet = stock.balance_sheet
    cash_flow = stock.cashflow

    return income_statement, balance_sheet, cash_flow


def calculate_financial_ratios(ticker, income_stmt, balance_sheet):
    # Extract the latest year data
    latest_year = income_stmt.columns[0]

    revenue = income_stmt.loc['Total Revenue', latest_year]
    net_income = income_stmt.loc['Net Income', latest_year]
    total_assets = balance_sheet.loc['Total Assets', latest_year]
    total_equity = balance_sheet.loc['Stockholders Equity', latest_year]

    # Compute critical ratios
    profit_margin = net_income / revenue
    roe = net_income / total_equity
    roa = net_income / total_assets

    # Return structured results
    return {
        "Ticker": ticker,
        "Total Revenue": revenue,
        "Net Income": net_income,
        "Profit Margin": profit_margin,
        "ROE": roe,
        "ROA": roa
    }


def create_ratios_chart(ratios):
    # Plot 3 key financial ratios
    ratio_names = ['Profit Margin', 'ROE', 'ROA']
    ratio_values = [
        ratios['Profit Margin'],
        ratios['ROE'],
        ratios['ROA']
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(ratio_names, ratio_values, color=['blue', 'green', 'orange'])
    plt.title(f"Financial Ratios Analysis: {ratios['Ticker']}")
    plt.ylabel('Ratio Value')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig('financial_ratios.png', dpi=300, bbox_inches='tight')
    plt.close()


def stock_financial_analysis(ticker):
    try:
        # Step 1: Get data
        income, balance, cash = get_financial_data(ticker)

        # Step 2: Calculate ratios
        ratios = calculate_financial_ratios(ticker, income, balance)

        # Step 3: Create chart
        create_ratios_chart(ratios)

        # Step 4: Generate final report
        report = f"""
📊 Stock Financial Analysis Report: {ticker}
------------------------------------------------
Total Revenue: ${ratios['Total Revenue']:,.0f}
Net Income: ${ratios['Net Income']:,.0f}
Profit Margin: {ratios['Profit Margin']:.2%}
Return on Equity (ROE): {ratios['ROE']:.2%}
Return on Assets (ROA): {ratios['ROA']:.2%}
------------------------------------------------
Chart has been generated successfully.
"""
        return report

    except Exception as e:
        return f"❌ Error: {e}"


print(stock_financial_analysis("AAPL"))




