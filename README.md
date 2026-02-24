
# Tesla Turnaround Analysis (2008–2023)

This project analyzes the financial transformation of Tesla after the 2008 financial crisis through 2023.

The objective is to explore revenue growth, profitability evolution, and the relationship between financial performance and stock price.

The project implements a data processing pipeline in Python followed by exploratory data analysis and visualization.

---

## Project Structure


tesla-turnaround-analysis
│
├── data_processed/
│   ├── tesla_financials_processed.csv
│   └── tesla_stock_yearly.csv
│
├── data_raw/
│   ├── tesla_financials_raw.csv
│   └── tesla_stock.csv
│
├── images/
│   ├── revenue.png
│   ├── revenue_growth.png
│   ├── profitability_margins.png
│   ├── profit_turnaround.png
│   ├── revenue_vs_stock.png
│   └── powerbi_dashboard.png
│
├── notebooks/
│   └── tesla_analysis.ipynb
│
├── src/
│   └── data/
│       ├── financials_processing.py
│       └── pipeline.py
│
├── requirements.txt
└── README.md

---

## Data Pipeline

The project includes a Python pipeline for transforming raw financial and stock market data.

Pipeline stages:

1. Raw data ingestion
2. Financial data cleaning
3. Financial metric calculation
4. Stock data aggregation (yearly)
5. Export of processed datasets

Pipeline entry point:

src/data/pipeline.py

Financial transformation logic:

src/data/financials_processing.py

---

## Analysis

Exploratory analysis is performed in:

notebooks/tesla_analysis.ipynb

The notebook generates visualizations and insights using Python.

---

## Visualizations

### Tesla Annual Revenue (2008–2023)

![Tesla Revenue](images/revenue_growth.png)

---

### Tesla Year-over-Year Revenue Growth

![Revenue Growth](images/revenue_growth_yoy.png)

---

### Tesla Profitability Margins

![Profit Margins](images/profit_margins.png)

---

### Tesla Profitability Turnaround

![Profit Turnaround](images/profit_turnaround.png)

---

### Tesla Revenue vs Stock Price

![Revenue vs Stock](images/revenue_vs_stock.png)

## Power BI Dashboard

Final dashboard built in Power BI using the processed dataset.

![Power BI Dashboard](images/Tesla_Turnaround_Analysis.jpg)

---

## Data Sources

Financial statements data and historical stock price data were used in the analysis.

Stock market data collected using:

yfinance

---

## Environment Setup

Clone the repository:

git clone https://github.com/ClebersonFlores/tesla-turnaround-analysis.git

Navigate to the project directory:

cd tesla-turnaround-analysis

Create a virtual environment:

python -m venv venv

Activate the environment:

Windows

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

---

## Running the Data Pipeline

Execute the pipeline:

python src/data/pipeline.py

This script processes the raw datasets and generates the processed data used in the analysis.

---

## Author

Cleberson Flores  
Junior Data Analyst
