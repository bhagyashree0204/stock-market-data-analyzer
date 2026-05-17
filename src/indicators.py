from ta.trend import SMAIndicator, EMAIndicator, MACD
from ta.momentum import RSIIndicator
from src.database import create_connection

def calculate_indicators(df):
    df = df.copy()

    df["sma20"] = SMAIndicator(df["close_price"], window=20).sma_indicator()
    df["sma50"] = SMAIndicator(df["close_price"], window=50).sma_indicator()
    df["ema20"] = EMAIndicator(df["close_price"], window=20).ema_indicator()

    df["rsi14"] = RSIIndicator(df["close_price"], window=14).rsi()

    macd = MACD(df["close_price"])
    df["macd"] = macd.macd()
    df["macd_signal"] = macd.macd_signal()
    df["macd_hist"] = macd.macd_diff()

    df["daily_return"] = df["close_price"].pct_change()
    df["volatility"] = df["daily_return"].rolling(20).std()

    return df.dropna()

def save_indicators(ticker, df):
    conn = create_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
        INSERT INTO indicators_daily
        (ticker, date, sma20, sma50, ema20, rsi14, macd, macd_signal, macd_hist, daily_return, volatility)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        ON DUPLICATE KEY UPDATE
        sma20=VALUES(sma20),
        sma50=VALUES(sma50),
        ema20=VALUES(ema20),
        rsi14=VALUES(rsi14),
        macd=VALUES(macd),
        macd_signal=VALUES(macd_signal),
        macd_hist=VALUES(macd_hist),
        daily_return=VALUES(daily_return),
        volatility=VALUES(volatility)
        """, (
            ticker,
            row["date"].date() if hasattr(row["date"], "date") else row["date"],
            float(row["sma20"]),
            float(row["sma50"]),
            float(row["ema20"]),
            float(row["rsi14"]),
            float(row["macd"]),
            float(row["macd_signal"]),
            float(row["macd_hist"]),
            float(row["daily_return"]),
            float(row["volatility"])
        ))

    conn.commit()
    conn.close()

def generate_signal(df):
    latest = df.iloc[-1]

    if latest["close_price"] > latest["sma20"] > latest["sma50"] and latest["rsi14"] < 70 and latest["macd"] > latest["macd_signal"]:
        return "BUY"

    elif latest["close_price"] < latest["sma20"] < latest["sma50"] and latest["macd"] < latest["macd_signal"]:
        return "SELL"

    return "HOLD"