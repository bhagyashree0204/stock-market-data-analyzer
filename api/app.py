from fastapi import FastAPI
from src.data_fetcher import fetch_stock_data
from src.indicators import calculate_indicators, generate_signal
from src.backtest import run_sma_backtest

app = FastAPI(title="Stock Market Data Analyzer API")

@app.get("/")
def home():
    return {"message": "Stock Market Data Analyzer API is running"}

@app.get("/analyze/{ticker}")
def analyze_stock(ticker: str, start: str = "2023-01-01", end: str = "2025-01-01"):
    df = fetch_stock_data(ticker, start, end)

    if df.empty:
        return {"error": "No data found"}

    df = calculate_indicators(df)
    signal = generate_signal(df)
    result = run_sma_backtest(df)
    latest = df.iloc[-1]

    return {
        "ticker": ticker,
        "latest_close": round(float(latest["close_price"]), 2),
        "sma20": round(float(latest["sma20"]), 2),
        "sma50": round(float(latest["sma50"]), 2),
        "ema20": round(float(latest["ema20"]), 2),
        "rsi14": round(float(latest["rsi14"]), 2),
        "macd": round(float(latest["macd"]), 2),
        "signal": signal,
        "backtest": {
            "total_return": round(float(result["total_return"]), 4),
            "max_drawdown": round(float(result["max_drawdown"]), 4),
            "sharpe_ratio": round(float(result["sharpe_ratio"]), 2)
        }
    }