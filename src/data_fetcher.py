import yfinance as yf
import pandas as pd
from src.database import create_connection

def fetch_stock_data(ticker, start_date, end_date):
    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        progress=False,
        auto_adjust=False
    )

    if df.empty:
        return pd.DataFrame()

    df.reset_index(inplace=True)

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.columns = [str(col).strip().lower().replace(" ", "_") for col in df.columns]

    if "adj_close" not in df.columns:
        df["adj_close"] = df["close"]

    df = df.rename(columns={
        "date": "date",
        "open": "open_price",
        "high": "high_price",
        "low": "low_price",
        "close": "close_price",
        "volume": "volume"
    })

    return df[[
        "date",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "adj_close",
        "volume"
    ]]


def save_stock_data(ticker, df):
    conn = create_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
        INSERT INTO candles_daily
        (ticker, date, open_price, high_price, low_price, close_price, adj_close, volume)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        ON DUPLICATE KEY UPDATE
        open_price=VALUES(open_price),
        high_price=VALUES(high_price),
        low_price=VALUES(low_price),
        close_price=VALUES(close_price),
        adj_close=VALUES(adj_close),
        volume=VALUES(volume)
        """, (
            ticker,
            row["date"].date() if hasattr(row["date"], "date") else row["date"],
            float(row["open_price"]),
            float(row["high_price"]),
            float(row["low_price"]),
            float(row["close_price"]),
            float(row["adj_close"]),
            int(row["volume"])
        ))

    conn.commit()
    conn.close()