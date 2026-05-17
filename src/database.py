import mysql.connector

def create_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="stock_market_analyzer"
    )

def create_database():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )
    cur = conn.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS stock_market_analyzer")
    conn.commit()
    conn.close()

def create_tables():
    conn = create_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS candles_daily (
        ticker VARCHAR(20),
        date DATE,
        open_price FLOAT,
        high_price FLOAT,
        low_price FLOAT,
        close_price FLOAT,
        adj_close FLOAT,
        volume BIGINT,
        PRIMARY KEY (ticker, date)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS indicators_daily (
        ticker VARCHAR(20),
        date DATE,
        sma20 FLOAT,
        sma50 FLOAT,
        ema20 FLOAT,
        rsi14 FLOAT,
        macd FLOAT,
        macd_signal FLOAT,
        macd_hist FLOAT,
        daily_return FLOAT,
        volatility FLOAT,
        PRIMARY KEY (ticker, date)
    )
    """)

    conn.commit()
    conn.close()