# 📈 Stock Market Data Analyzer

A Python-based Stock Market Data Analyzer that fetches historical stock market data, cleans and processes it, calculates returns, moving averages, volatility, highest/lowest prices, generates visual charts, creates final summary reports, and provides an optional Streamlit dashboard for interactive analysis.

> ⚠️ Disclaimer: This project is created for educational and learning purposes only. It is not financial advice, investment advice, or trading recommendation.

---

## 📌 Project Overview

The **Stock Market Data Analyzer** is an industry-oriented Python project designed to analyze stock market data using public data sources such as Yahoo Finance or local CSV files.

This project allows users to enter a stock ticker symbol like `AAPL`, `TSLA`, `RELIANCE.NS`, or `TCS.NS`, fetch historical stock data, clean the data, calculate important financial metrics, generate charts, and produce a final report.

The project is useful for students who want to build a strong GitHub portfolio project for roles such as:

- Python Developer
- Data Analyst
- Financial Analyst
- Business Analyst
- FinTech Analyst
- Data Visualization Analyst

---

## ❓ Problem Statement

Stock market data is available publicly, but raw data is difficult to understand directly.

Raw stock data usually contains columns like:

- Date
- Open
- High
- Low
- Close
- Volume

However, this raw data does not directly answer important questions such as:

- Is the stock in an uptrend or downtrend?
- What is the average daily return?
- How volatile is the stock?
- What was the highest and lowest closing price?
- How is the stock performing over time?
- What insights can be generated from historical prices?

This project solves the problem by converting raw stock data into useful financial insights, charts, and reports.

---

## 🏢 Industry Relevance

Stock market data analysis is widely used in the finance, investment, and FinTech industries.

Companies use stock data analysis for:

- Investment research
- Market tracking
- Trend analysis
- Portfolio monitoring
- Risk analysis
- Trading strategy research
- Financial reporting
- Business decision-making

This project demonstrates how Python can be used to collect, clean, analyze, visualize, and report stock market insights in a structured way.

---

## 🚀 Features

### Data Collection

- Fetch historical stock data using `yfinance`
- Load stock data from CSV file as fallback
- Save raw stock data locally

### Data Cleaning

- Remove duplicate records
- Handle missing values
- Convert date column into proper datetime format
- Sort data by date
- Keep important columns only

### Stock Analysis

- Calculate daily returns
- Calculate 20-day Simple Moving Average
- Calculate 50-day Simple Moving Average
- Calculate 20-day Exponential Moving Average
- Calculate rolling volatility
- Find highest closing price
- Find lowest closing price
- Identify stock trend

### Visualization

- Stock price trend chart
- Moving average chart
- Return distribution chart
- Volatility chart

### Report Generation

- Generate final CSV summary report
- Generate final text summary report
- Save analyzed data as CSV
- Save charts as PNG files

### Streamlit Dashboard

- Interactive stock symbol input
- Select time period and interval
- Upload custom CSV file
- View summary metrics
- View charts
- Download analyzed CSV
- Download summary report

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical calculations |
| yfinance | Stock market data fetching |
| Matplotlib | Chart generation |
| Seaborn | Return distribution chart |
| Streamlit | Interactive dashboard |
| CSV | Data storage and report output |
| GitHub | Version control and project hosting |

---

## 📁 Folder Structure

```text
Stock-Market-Data-Analyzer/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── sample/
│
├── notebooks/
│
├── src/
│   ├── data_collection.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── report_generator.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── outputs/
│   ├── charts/
│   ├── screenshots/
│   └── csv_outputs/
│
├── images/
│
├── reports/
│
├── docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

## 📂 Folder Explanation

### `data/`

Stores stock market data.

- `data/raw/` contains raw downloaded stock data.
- `data/processed/` contains cleaned and processed stock data.
- `data/sample/` can contain small sample datasets for GitHub.

### `notebooks/`

Stores Jupyter Notebook experiments and exploratory analysis.

### `src/`

Contains the main Python source code.

- `data_collection.py` fetches stock data from Yahoo Finance or CSV.
- `data_cleaning.py` cleans raw stock data.
- `analysis.py` calculates returns, moving averages, volatility, and summary metrics.
- `visualization.py` generates charts.
- `report_generator.py` creates final reports.

### `dashboard/`

Contains the Streamlit dashboard file.

### `outputs/`

Stores generated project outputs.

- `outputs/charts/` contains chart images.
- `outputs/screenshots/` contains project screenshots.
- `outputs/csv_outputs/` contains analyzed CSV outputs.

### `images/`

Stores selected images used in README.

### `reports/`

Stores final CSV and text reports.

### `docs/`

Stores additional project documentation.

---

## ⚙️ Installation Guide

### Step 1: Clone the Repository

```bash
git clone https://github.com/Swijay/Stock-Market-Data-Analyzer.git
```

```bash
cd Stock-Market-Data-Analyzer
```

---

### Step 2: Create Virtual Environment

#### Windows

```bash
python -m venv venv
```

```bash
.\venv\Scripts\Activate.ps1
```

#### Mac/Linux

```bash
python3 -m venv venv
```

```bash
source venv/bin/activate
```

---

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

---

## 📦 Required Libraries

The project uses the following Python libraries:

```txt
pandas
numpy
yfinance
matplotlib
seaborn
streamlit
```

---

## ▶️ How to Run the Project

### Run Complete Python Pipeline

```bash
python main.py
```

Example input:

```text
Enter stock symbol, example AAPL, TSLA, RELIANCE.NS: AAPL

Choose data source:
1. Fetch data using yfinance
2. Load data from CSV file

Enter choice 1 or 2: 1
Enter period, example 6mo, 1y, 2y, 5y: 1y
Enter interval, example 1d, 1wk, 1mo: 1d
```

---

## 📊 Run Streamlit Dashboard

### Windows

```bash
streamlit run dashboard\streamlit_app.py
```

### Mac/Linux

```bash
streamlit run dashboard/streamlit_app.py
```

The dashboard will open at:

```text
http://localhost:8501
```

---

## 🧪 Example Stock Symbols

### US Stocks

```text
AAPL
MSFT
TSLA
NVDA
GOOGL
AMZN
META
```

### Indian Stocks

```text
RELIANCE.NS
TCS.NS
INFY.NS
HDFCBANK.NS
SBIN.NS
ITC.NS
```

---

## 📈 Sample Output

After running the project, the terminal will show output like:

```text
============================================================
STOCK MARKET DATA ANALYZER
============================================================

Fetching data for AAPL from Yahoo Finance...
Raw stock data saved at: data/raw/AAPL_1y_1d.csv

Cleaning stock data...
Data cleaning completed.
Cleaned data saved at: data/processed/AAPL_cleaned.csv

Running stock analysis...
Analyzed data saved at: outputs/csv_outputs/AAPL_analyzed_data.csv

Generating visualizations...
Saved chart: outputs/charts/AAPL_price_trend.png
Saved chart: outputs/charts/AAPL_moving_averages.png
Saved chart: outputs/charts/AAPL_return_distribution.png
Saved chart: outputs/charts/AAPL_volatility.png

CSV report saved at: reports/AAPL_final_summary_report.csv
Text report saved at: reports/AAPL_final_summary_report.txt

Project pipeline completed successfully!
```

---

## 📄 Sample Final Report

```text
STOCK MARKET DATA ANALYZER
FINAL SUMMARY REPORT
==================================================

Stock Symbol: AAPL

Start Date: 2025-05-01
End Date: 2026-05-01
First Close Price: 180.25
Last Close Price: 198.40
Price Change: 18.15
Price Change %: 10.07
Average Daily Return %: 0.0521
Best Day Return %: 4.25
Worst Day Return %: -3.80
Daily Volatility %: 1.45
Annualized Volatility %: 23.02
Trend: Uptrend
Highest Close Price: 212.33
Lowest Close Price: 165.70

Final Insight:
The stock is currently showing an Uptrend. During the selected period, the stock changed by 10.07%. The annualized volatility is 23.02%, which indicates Medium Risk. The stock has shown positive price movement during the selected period. This report is for educational analysis only and not financial advice.
```

---

## 🖼️ Screenshots

Add your screenshots inside:

```text
outputs/screenshots/
```

Recommended screenshots:

```text
project_structure.png
streamlit_dashboard.png
price_trend_chart.png
moving_average_chart.png
return_distribution_chart.png
volatility_chart.png
final_report.png
github_repo_preview.png
```

Example README image syntax:

```md
![Dashboard Preview](outputs/screenshots/streamlit_dashboard.png)
```

```md
![Moving Average Chart](outputs/charts/AAPL_moving_averages.png)
```

---

## 📊 Generated Charts

The project generates the following charts:

### 1. Price Trend Chart

Shows how the stock closing price changed over time.

### 2. Moving Average Chart

Shows closing price with:

- SMA 20
- SMA 50
- EMA 20

### 3. Return Distribution Chart

Shows the distribution of daily returns.

### 4. Volatility Chart

Shows 20-day rolling volatility.

---

## 📁 Generated Output Files

After running the project, output files are created in:

```text
data/raw/
data/processed/
outputs/csv_outputs/
outputs/charts/
reports/
```

Example files:

```text
data/raw/AAPL_1y_1d.csv
data/processed/AAPL_cleaned.csv
outputs/csv_outputs/AAPL_analyzed_data.csv
outputs/charts/AAPL_price_trend.png
outputs/charts/AAPL_moving_averages.png
outputs/charts/AAPL_return_distribution.png
outputs/charts/AAPL_volatility.png
reports/AAPL_final_summary_report.csv
reports/AAPL_final_summary_report.txt
```

---

## 🧠 Learning Outcomes

Through this project, I learned:

- How to fetch stock market data using Python
- How to use Yahoo Finance data through `yfinance`
- How to clean financial time-series data
- How to calculate daily returns
- How to calculate moving averages
- How to calculate volatility
- How to identify basic stock trends
- How to analyze highest and lowest prices
- How to generate stock price charts
- How to create return distribution charts
- How to create final CSV and text reports
- How to build a Streamlit dashboard
- How to structure a GitHub-ready Python project

---

## 🔮 Future Improvements

Possible future upgrades:

- Add RSI and MACD indicators
- Add Bollinger Bands
- Add portfolio analysis
- Add watchlist support
- Add FastAPI backend
- Add candlestick charts
- Add stock comparison feature
- Add alerts for price movement
- Add database support
- Add machine learning-based prediction
- Deploy dashboard online

---

## 👨‍💻 Author

**Swijay Singh**

B.Tech IT Student  
Python | Data Analytics | Machine Learning | Financial Analytics  

GitHub: [https://github.com/Swijay/Stock-Market-Data-Analyzer.git]

---

## ⚠️ Disclaimer

This project is created only for educational and research purposes.

It does not provide:

- Financial advice
- Investment advice
- Trading advice
- Buy/Sell recommendations
- Guaranteed predictions

Stock market investment involves risk. Always do your own research or consult a certified financial advisor before making any investment decision.

---

## ⭐ Project Summary

The **Stock Market Data Analyzer** is a Python-based financial analytics project that collects stock market data, cleans it, analyzes returns and volatility, calculates moving averages, creates visual charts, generates reports, and provides an optional Streamlit dashboard.

This project is suitable for students and beginners who want to build a strong GitHub portfolio project in Python, Data Analysis, Financial Analytics, and FinTech.
