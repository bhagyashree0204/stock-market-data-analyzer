def generate_report(ticker, df, signal, backtest_result):
    latest = df.iloc[-1]

    report = f"""
STOCK MARKET DATA ANALYSIS REPORT

Stock Symbol: {ticker}

Latest Closing Price: ${latest["close_price"]:.2f}
SMA 20: ${latest["sma20"]:.2f}
SMA 50: ${latest["sma50"]:.2f}
EMA 20: ${latest["ema20"]:.2f}
RSI 14: {latest["rsi14"]:.2f}
MACD: {latest["macd"]:.2f}

Trading Signal: {signal}

Backtest Summary:
Total Return: {backtest_result["total_return"]:.2%}
Max Drawdown: {backtest_result["max_drawdown"]:.2%}
Sharpe Ratio: {backtest_result["sharpe_ratio"]:.2f}

DISCLAIMER:
This project is for educational purposes only.
This is not financial advice.
"""
    return report