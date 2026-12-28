import os
import pandas as pd

def process_financials(raw_path: str, processed_path: str):
    financials = pd.read_csv(os.path.join(raw_path, "tesla_financials_raw.csv"))
    stock = pd.read_csv(os.path.join(raw_path, "tesla_stock.csv"))

    # Process financials
    financials['year'] = financials['year'].astype(int)
    if 'operating_margin_pct' not in financials.columns:
        financials['operating_margin_pct'] = financials['operating_income'] / financials['revenue'] * 100
    if 'net_margin_pct' not in financials.columns:
        financials['net_margin_pct'] = financials['net_income'] / financials['revenue'] * 100
    if 'revenue_growth_pct' not in financials.columns:
        financials = financials.sort_values('year').reset_index(drop=True)
        financials['revenue_growth_pct'] = financials['revenue'].pct_change() * 100

    financials['profit_status'] = financials['net_income'].gt(0).map({True: 'Profit', False: 'Loss'})

    # Process stock
    stock['year'] = pd.to_datetime(stock['Date']).dt.year
    stock['Close'] = pd.to_numeric(stock['Close'], errors='coerce')
    # Same period as the financial statements
    stock = stock[stock['year'] <= financials['year'].max()]
    stock_yearly = stock.groupby('year')['Close'].mean().reset_index()

    # Save processed data
    os.makedirs(processed_path, exist_ok=True)
    financials.to_csv(os.path.join(processed_path, "tesla_financials_processed.csv"), index=False)
    stock_yearly.to_csv(os.path.join(processed_path, "tesla_stock_yearly.csv"), index=False)

    return financials, stock_yearly

