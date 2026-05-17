# 📈 Stock Market Data Analyzer & Financial Risk Dashboard

A professional FinTech-style stock market analytics platform built using **Python, Streamlit, FastAPI, MySQL, Plotly, and Yahoo Finance APIs**.

This project analyzes historical stock market data, computes technical indicators, generates trading signals, performs backtesting, and visualizes financial insights through an interactive premium dashboard.

---

# 🚀 Project Overview

The **Stock Market Data Analyzer** is designed to simulate a real-world financial analytics system used by:

* FinTech companies
* Quantitative analysts
* Financial analysts
* Trading platforms
* Investment research teams

The system fetches stock market data, processes it, calculates technical indicators, analyzes trends, and generates trading insights using data-driven methods.

---

# 🎯 Objectives

* Analyze historical stock data
* Generate technical indicators
* Visualize stock price movements
* Calculate volatility and returns
* Generate Buy/Sell/Hold signals
* Perform SMA crossover backtesting
* Build a premium finance dashboard
* Provide API-ready architecture

---

# 🛠️ Tech Stack

| Technology | Purpose                  |
| ---------- | ------------------------ |
| Python     | Core programming         |
| Streamlit  | Interactive dashboard    |
| FastAPI    | Backend API              |
| MySQL      | Database storage         |
| Pandas     | Data analysis            |
| NumPy      | Numerical computations   |
| Plotly     | Financial visualizations |
| yfinance   | Stock market data        |
| ta         | Technical indicators     |

---

# 📊 Features

## 📈 Financial Analytics

* Candlestick Charts
* SMA 20 & SMA 50
* EMA 20
* RSI Indicator
* MACD Indicator
* Volatility Analysis
* Daily Returns
* Risk Analysis

## 🤖 Trading Intelligence

* Buy Signal
* Sell Signal
* Hold Signal
* SMA Crossover Strategy
* Momentum Analysis

## 📉 Visualization

* Interactive Plotly Charts
* Dark FinTech Dashboard
* Real-time Indicator Analysis
* Stock Comparison Dashboard

## ⚡ Backend

* FastAPI Integration
* MySQL Database
* Modular Architecture
* API-ready Design

---

# 📁 Folder Structure

```text
Stock-Market-Data-Analyzer/
│
├── app/
│   └── app.py
│
├── api/
│   └── app.py
│
├── src/
│   ├── database.py
│   ├── data_fetcher.py
│   ├── indicators.py
│   ├── backtest.py
│   ├── report_generator.py
│   └── utils.py
│
├── data/
├── db/
├── outputs/
├── images/
├── reports/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/bhagyashree0202/stock-market-data-analyzer-dashboard.git
```

## 2️⃣ Navigate to Project

```bash
cd stock-market-data-analyzer-dashboard
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🗄️ MySQL Setup

Open MySQL and run:

```sql
CREATE DATABASE stock_market_analyzer;
```

Then update:

```python
src/database.py
```

Replace:

```python
password="YOUR_MYSQL_PASSWORD"
```

with your actual MySQL password.

---

# ▶️ Run Project

## Run Main Pipeline

```bash
python main.py
```

## Run Streamlit Dashboard

```bash
streamlit run app/app.py --server.port 8502
```

## Run FastAPI Backend

```bash
uvicorn api.app:app --reload
```

---

# 🌐 API Documentation

Open in browser:

```text
http://127.0.0.1:8000/docs
```

---

# 📸 Dashboard Screenshots

## Recommended Screenshots

* Dashboard Home
* Candlestick Chart
* RSI Indicator
* MACD Analysis
* Trading Signals
* Stock Comparison
* FastAPI Docs
* MySQL Database
* Final Report
* GitHub Repository

---

# 📊 Technical Indicators Used

| Indicator  | Purpose                       |
| ---------- | ----------------------------- |
| SMA        | Trend identification          |
| EMA        | Price smoothing               |
| RSI        | Overbought/Oversold detection |
| MACD       | Momentum analysis             |
| Volatility | Risk measurement              |

---

# 🧠 Trading Signal Logic

## BUY Signal

Generated when:

* Price > SMA20 > SMA50
* RSI < 70
* MACD > Signal Line

## SELL Signal

Generated when:

* Price < SMA20 < SMA50
* MACD < Signal Line

## HOLD Signal

Generated during mixed market conditions.

---

# 📈 Backtesting Strategy

This project includes:

* SMA20 vs SMA50 crossover strategy
* Equity curve generation
* Return calculation
* Max drawdown analysis
* Sharpe ratio analysis

---

# 🔥 Industry Relevance

This project demonstrates skills used in:

* Financial Analytics
* Quantitative Finance
* FinTech Engineering
* Data Science
* Financial Data Visualization
* API Development
* Time-Series Analysis

---

# 💼 Resume Project Title

## AI-Powered Stock Market Data Analyzer & Financial Risk Dashboard

---

# 🎥 Demo Workflow

1. Enter stock symbol
2. Analyze candlestick chart
3. View RSI & MACD
4. Check trading signals
5. Compare multiple stocks
6. Download report
7. Explore API endpoints

---

# 📚 Learning Outcomes

Through this project, I learned:

* Financial data analysis
* Time-series processing
* Technical indicators
* Dashboard development
* API development
* Database integration
* Backtesting concepts
* Financial visualization

---

# ⚠️ Disclaimer

This project is created for **educational purposes only**.

It is **NOT financial advice** and should not be used for real investment decisions.

---

# 👩‍💻 Author

**Bhagyashree Jadhav**

B.Tech Electronics & Telecommunication Engineering Student
Aspiring AI/ML & Data Science Engineer
Passionate about FinTech, Analytics, and Financial Data Visualization
