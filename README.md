# Tesla Financial Turnaround Analysis (2008–2023)

> A data engineering and analysis project that tracks Tesla's financial transformation — from near-bankruptcy in 2008 to becoming one of the world's most valuable automakers by 2023.

---

##  What This Project Does

This project builds a **Python data pipeline** that processes raw Tesla financial and stock market data, then produces:

- Cleaned, analysis-ready datasets
- Interactive visualizations using **Plotly**
- Exploratory analysis in a **Jupyter Notebook**
- A business intelligence dashboard in **Power BI**

Key questions answered:

- How did Tesla's revenue evolve from 2008 to 2023?
- When did Tesla become consistently profitable?
- What is the relationship between revenue growth and stock price?

---

##  Project Structure

```
tesla-turnaround-analysis/
│
├── data_raw/                        # Source data (untouched)
│   ├── tesla_financials_raw.csv     # Raw financial statements
│   └── tesla_stock.csv              # Raw daily stock price data
│
├── data_processed/                  # Output of the pipeline
│   ├── tesla_financials_processed.csv
│   └── tesla_stock_yearly.csv
│
├── src/
│   └── data/
│       ├── pipeline.py              # Pipeline entry point — run this first
│       └── financials_processing.py # Data transformation logic
│
├── notebooks/
│   └── tesla_analysis.ipynb         # EDA, charts, and insights
│
├── images/                          # Exported chart images + Power BI screenshot
│
├── requirements.txt
└── README.md
```

---

##  How the Data Pipeline Works

The pipeline (`src/data/pipeline.py`) runs through 5 sequential stages:

| Step | Description |
|------|-------------|
| 1 | Ingest raw financial and stock CSV files |
| 2 | Clean and normalize financial data |
| 3 | Calculate financial metrics (margins, YoY growth, etc.) |
| 4 | Aggregate daily stock data into yearly summaries |
| 5 | Export processed datasets to `data_processed/` |

The transformation logic lives in `financials_processing.py` and is invoked by the pipeline orchestrator.

---

##  How to Run

### Prerequisites

- Python **3.8+**
- `pip` package manager

---

### Step 1 — Clone the repository

```bash
git clone https://github.com/ClebersonFlores/tesla-turnaround-analysis.git
cd tesla-turnaround-analysis
```

---

### Step 2 — Create and activate a virtual environment

```bash
# Create the environment
python -m venv venv

# Activate — macOS / Linux
source venv/bin/activate

# Activate — Windows
venv\Scripts\activate
```

---

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

---

### Step 4 — Run the data pipeline

```bash
python src/data/pipeline.py
```

This will read from `data_raw/` and write cleaned outputs to `data_processed/`.

---

### Step 5 — Open the analysis notebook

```bash
jupyter notebook notebooks/tesla_analysis.ipynb
```

Run all cells to generate the full set of visualizations and insights.

---

### Step 6 — (Optional) Open the Power BI Dashboard

Open the `.pbix` file (if included) in **Power BI Desktop** using the processed CSVs from `data_processed/` as the data source.

---

##  Visualizations

### Annual Revenue (2008–2023)
![Revenue Growth](images/revenue_growth.png)

### Year-over-Year Revenue Growth
![YoY Revenue Growth](images/revenue_growth_yoy.png)

### Profitability Margins
![Profit Margins](images/profit_margins.png)

### Profitability Turnaround
![Profit Turnaround](images/profit_turnaround.png)

### Revenue vs. Stock Price
![Revenue vs Stock](images/revenue_vs_stock.png)

### Power BI Dashboard
![Power BI Dashboard](images/Tesla_Turnaround_Analysis.jpg)

---

##  Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.8+ | Data processing and analysis |
| Pandas | Data wrangling and transformation |
| Plotly | Interactive visualizations |
| yfinance | Historical stock price collection |
| Jupyter Notebook | Exploratory data analysis |
| Power BI | Business intelligence dashboard |

---

##  Data Sources

- **Tesla Financial Statements** — Annual figures in USD thousands (2008–2023) from [SEC EDGAR](https://data.sec.gov/api/xbrl/companyfacts/CIK0001318605.json); 2008 from the company's [10-K filing](https://www.sec.gov/Archives/edgar/data/0001318605/000119312511054847/d10k.htm)
- **Tesla Stock Price** — Historical daily prices collected via [`yfinance`](https://pypi.org/project/yfinance/), aggregated yearly

---

##  Author

**Cleberson Flores** — Junior Data Analyst  
[GitHub Profile](https://github.com/ClebersonFlores)