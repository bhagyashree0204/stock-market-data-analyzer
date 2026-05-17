import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from datetime import date, timedelta
import os

st.set_page_config(
    page_title="Stock Market Data Analyzer",
    page_icon="📈",
    layout="wide"
)
st.markdown("""
<style>

/* Hide Streamlit top header */
header {
    visibility: hidden;
}

/* Hide menu */
#MainMenu {
    visibility: hidden;
}

/* Hide footer */
footer {
    visibility: hidden;
}

/* Remove top blank spacing */
.block-container {
    padding-top: 0.5rem;
}

/* Remove deploy button area */
[data-testid="stToolbar"] {
    display: none;
}

/* Remove top decoration */
[data-testid="stDecoration"] {
    display: none;
}

</style>
""", unsafe_allow_html=True)

os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
os.makedirs("reports", exist_ok=True)

st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.block-container {
    padding-top: 1.5rem;
}

.stApp {
    background: linear-gradient(135deg, #020617, #0f172a, #111827);
    color: white;
}

[data-testid="stSidebar"] {
    background: #020617;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: white;
}

.sub-title {
    font-size: 16px;
    color: #38bdf8;
    margin-bottom: 20px;
}

.metric-card {
    background: linear-gradient(145deg, #0f172a, #1e293b);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid rgba(148,163,184,0.25);
    box-shadow: 0 12px 30px rgba(0,0,0,0.35);
}

.metric-label {
    color: #cbd5e1;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #f8fafc;
    font-size: 26px;
    font-weight: 800;
}

.green {color: #22c55e; font-weight: 800;}
.red {color: #ef4444; font-weight: 800;}
.blue {color: #38bdf8; font-weight: 800;}

.section-title {
    font-size: 23px;
    font-weight: 800;
    margin-top: 22px;
    margin-bottom: 14px;
}

.card {
    background: linear-gradient(145deg, #0f172a, #1e293b);
    padding: 22px;
    border-radius: 18px;
    border: 1px solid rgba(148,163,184,0.25);
    box-shadow: 0 12px 30px rgba(0,0,0,0.35);
}

.signal-buy {
    background: rgba(34,197,94,0.15);
    border: 1px solid rgba(34,197,94,0.5);
    color: #22c55e;
    padding: 18px;
    border-radius: 16px;
    font-size: 22px;
    font-weight: 800;
    text-align: center;
}

.signal-sell {
    background: rgba(239,68,68,0.15);
    border: 1px solid rgba(239,68,68,0.5);
    color: #ef4444;
    padding: 18px;
    border-radius: 16px;
    font-size: 22px;
    font-weight: 800;
    text-align: center;
}

.signal-hold {
    background: rgba(245,158,11,0.15);
    border: 1px solid rgba(245,158,11,0.5);
    color: #f59e0b;
    padding: 18px;
    border-radius: 16px;
    font-size: 22px;
    font-weight: 800;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_stock_data(ticker, start_date, end_date):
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

    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]

    if "adj_close" not in df.columns:
        df["adj_close"] = df["close"]

    df.rename(columns={
        "date": "date",
        "open": "open_price",
        "high": "high_price",
        "low": "low_price",
        "close": "close_price",
        "volume": "volume"
    }, inplace=True)

    df = df[[
        "date",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "adj_close",
        "volume"
    ]]

    df["daily_return"] = df["close_price"].pct_change()
    df["daily_return_percent"] = df["daily_return"] * 100
    df["sma20"] = df["close_price"].rolling(20).mean()
    df["sma50"] = df["close_price"].rolling(50).mean()
    df["ema20"] = df["close_price"].ewm(span=20, adjust=False).mean()
    df["volatility"] = df["daily_return"].rolling(20).std()

    delta = df["close_price"].diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss
    df["rsi14"] = 100 - (100 / (1 + rs))

    df["macd"] = df["close_price"].ewm(span=12, adjust=False).mean() - df["close_price"].ewm(span=26, adjust=False).mean()
    df["macd_signal"] = df["macd"].ewm(span=9, adjust=False).mean()

    return df.dropna()


def get_signal(df):
    latest = df.iloc[-1]

    if (
        latest["close_price"] > latest["sma20"]
        and latest["sma20"] > latest["sma50"]
        and latest["rsi14"] < 70
        and latest["macd"] > latest["macd_signal"]
    ):
        return "BUY", "Bullish momentum detected using SMA, RSI, and MACD."

    elif (
        latest["close_price"] < latest["sma20"]
        and latest["sma20"] < latest["sma50"]
        and latest["macd"] < latest["macd_signal"]
    ):
        return "SELL", "Bearish momentum detected using SMA and MACD."

    else:
        return "HOLD", "Mixed signals detected. Wait for stronger confirmation."


st.sidebar.title("📊 Stock Controls")

ticker = st.sidebar.text_input("Enter Stock Symbol", "AAPL").upper()

today = date.today()
start_date = st.sidebar.date_input("Start Date", today - timedelta(days=365))
end_date = st.sidebar.date_input("End Date", today)

show_sma20 = st.sidebar.checkbox("Show SMA 20", True)
show_sma50 = st.sidebar.checkbox("Show SMA 50", True)
show_ema20 = st.sidebar.checkbox("Show EMA 20", False)
show_volume = st.sidebar.checkbox("Show Volume", True)

page = st.sidebar.radio(
    "Select Page",
    ["📈 Dashboard", "📊 Technical Indicators", "🔁 Compare Stocks", "📄 Report", "ℹ️ About"]
)

df = load_stock_data(ticker, start_date, end_date)

st.markdown("<div class='main-title'>📈 Stock Market Data Analyzer</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Candlestick • RSI • MACD • SMA • EMA • Risk Analysis</div>", unsafe_allow_html=True)

if page == "📈 Dashboard":

    if df.empty:
        st.warning("No data found. Try AAPL, MSFT, TSLA, INFY.NS, RELIANCE.NS")
    else:
        latest_close = float(df["close_price"].iloc[-1])
        previous_close = float(df["close_price"].iloc[-2])
        change = latest_close - previous_close
        change_pct = (change / previous_close) * 100

        high_price = float(df["high_price"].max())
        low_price = float(df["low_price"].min())
        avg_volume = float(df["volume"].mean())
        first_close = float(df["close_price"].iloc[0])
        total_return = ((latest_close - first_close) / first_close) * 100
        volatility = float(df["daily_return"].std() * 100)

        c1, c2, c3, c4, c5 = st.columns(5)

        with c1:
            st.markdown(f"""
            <div class='metric-card'>
            <div class='metric-label'>Latest Close</div>
            <div class='metric-value'>${latest_close:.2f}</div>
            <div class='{"green" if change >= 0 else "red"}'>{change:+.2f} ({change_pct:+.2f}%)</div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class='metric-card'>
            <div class='metric-label'>Highest Price</div>
            <div class='metric-value'>${high_price:.2f}</div>
            <div class='green'>Period High</div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class='metric-card'>
            <div class='metric-label'>Lowest Price</div>
            <div class='metric-value'>${low_price:.2f}</div>
            <div class='red'>Period Low</div>
            </div>
            """, unsafe_allow_html=True)

        with c4:
            st.markdown(f"""
            <div class='metric-card'>
            <div class='metric-label'>Avg Volume</div>
            <div class='metric-value'>{avg_volume/1000000:.2f}M</div>
            <div class='blue'>Shares</div>
            </div>
            """, unsafe_allow_html=True)

        with c5:
            st.markdown(f"""
            <div class='metric-card'>
            <div class='metric-label'>Total Return</div>
            <div class='metric-value'>{total_return:+.2f}%</div>
            <div class='{"green" if total_return >= 0 else "red"}'>Performance</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div class='section-title'>🕯️ Candlestick Chart</div>", unsafe_allow_html=True)

        fig = go.Figure()

        fig.add_trace(go.Candlestick(
            x=df["date"],
            open=df["open_price"],
            high=df["high_price"],
            low=df["low_price"],
            close=df["close_price"],
            name="Candlestick",
            increasing_line_color="#22c55e",
            decreasing_line_color="#ef4444"
        ))

        if show_sma20:
            fig.add_trace(go.Scatter(
                x=df["date"],
                y=df["sma20"],
                mode="lines",
                name="SMA 20",
                line=dict(color="#3b82f6", width=2)
            ))

        if show_sma50:
            fig.add_trace(go.Scatter(
                x=df["date"],
                y=df["sma50"],
                mode="lines",
                name="SMA 50",
                line=dict(color="#f59e0b", width=2)
            ))

        if show_ema20:
            fig.add_trace(go.Scatter(
                x=df["date"],
                y=df["ema20"],
                mode="lines",
                name="EMA 20",
                line=dict(color="#a855f7", width=2)
            ))

        if show_volume:
            fig.add_trace(go.Bar(
                x=df["date"],
                y=df["volume"],
                name="Volume",
                yaxis="y2",
                marker_color="rgba(168,85,247,0.35)"
            ))

        fig.update_layout(
            template="plotly_dark",
            height=620,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.55)",
            xaxis=dict(rangeslider=dict(visible=False)),
            yaxis=dict(title="Price"),
            yaxis2=dict(title="Volume", overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h")
        )

        st.plotly_chart(fig, use_container_width=True)

        signal, signal_text = get_signal(df)

        st.markdown("<div class='section-title'>🤖 Trading Signal</div>", unsafe_allow_html=True)

        if signal == "BUY":
            st.markdown(f"<div class='signal-buy'>BUY SIGNAL ✅<br>{signal_text}</div>", unsafe_allow_html=True)
        elif signal == "SELL":
            st.markdown(f"<div class='signal-sell'>SELL SIGNAL ❌<br>{signal_text}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='signal-hold'>HOLD SIGNAL ⚠️<br>{signal_text}</div>", unsafe_allow_html=True)

        st.markdown("<div class='section-title'>📋 Latest Market Data</div>", unsafe_allow_html=True)
        st.dataframe(df.tail(12), use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download CSV", csv, f"{ticker}_stock_data.csv", "text/csv")

elif page == "📊 Technical Indicators":

    if df.empty:
        st.warning("No data available.")
    else:
        st.markdown("<div class='section-title'>📊 RSI Indicator</div>", unsafe_allow_html=True)

        fig_rsi = go.Figure()
        fig_rsi.add_trace(go.Scatter(
            x=df["date"],
            y=df["rsi14"],
            mode="lines",
            name="RSI",
            line=dict(color="#38bdf8", width=3)
        ))

        fig_rsi.add_hline(y=70, line_dash="dash", line_color="red")
        fig_rsi.add_hline(y=30, line_dash="dash", line_color="green")

        fig_rsi.update_layout(
            template="plotly_dark",
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.55)"
        )

        st.plotly_chart(fig_rsi, use_container_width=True)

        st.markdown("<div class='section-title'>📉 MACD Indicator</div>", unsafe_allow_html=True)

        fig_macd = go.Figure()

        fig_macd.add_trace(go.Scatter(
            x=df["date"],
            y=df["macd"],
            mode="lines",
            name="MACD",
            line=dict(color="#3b82f6", width=2)
        ))

        fig_macd.add_trace(go.Scatter(
            x=df["date"],
            y=df["macd_signal"],
            mode="lines",
            name="Signal Line",
            line=dict(color="#f59e0b", width=2)
        ))

        fig_macd.update_layout(
            template="plotly_dark",
            height=420,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.55)"
        )

        st.plotly_chart(fig_macd, use_container_width=True)

elif page == "🔁 Compare Stocks":

    st.markdown("<div class='section-title'>🔁 Compare Multiple Stocks</div>", unsafe_allow_html=True)

    symbols = st.text_input("Enter symbols separated by comma", "AAPL, MSFT, GOOGL, TSLA")
    stock_list = [s.strip().upper() for s in symbols.split(",")]

    comparison = pd.DataFrame()

    for stock in stock_list:
        temp = load_stock_data(stock, start_date, end_date)
        if not temp.empty:
            comparison[stock] = temp["close_price"].reset_index(drop=True)

    if comparison.empty:
        st.warning("No comparison data found.")
    else:
        fig = go.Figure()

        for stock in comparison.columns:
            fig.add_trace(go.Scatter(
                y=comparison[stock],
                mode="lines",
                name=stock
            ))

        fig.update_layout(
            template="plotly_dark",
            height=550,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(15,23,42,0.55)",
            title="Stock Price Comparison"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(comparison.tail(10), use_container_width=True)

elif page == "📄 Report":

    if df.empty:
        st.warning("No data available.")
    else:
        latest = df.iloc[-1]
        signal, signal_text = get_signal(df)

        total_return = ((df["close_price"].iloc[-1] - df["close_price"].iloc[0]) / df["close_price"].iloc[0]) * 100
        volatility = df["daily_return"].std() * 100

        report = f"""
STOCK MARKET DATA ANALYSIS REPORT

Stock Symbol: {ticker}
Period: {start_date} to {end_date}

Latest Close: ${latest["close_price"]:.2f}
SMA 20: ${latest["sma20"]:.2f}
SMA 50: ${latest["sma50"]:.2f}
EMA 20: ${latest["ema20"]:.2f}
RSI 14: {latest["rsi14"]:.2f}
MACD: {latest["macd"]:.2f}

Total Return: {total_return:.2f}%
Volatility: {volatility:.2f}%

Trading Signal: {signal}
Reason: {signal_text}

DISCLAIMER:
This project is for educational purposes only.
This is not financial advice.
"""

        st.text_area("Generated Report", report, height=420)

        st.download_button(
            "⬇️ Download Report",
            report,
            f"{ticker}_analysis_report.txt",
            "text/plain"
        )

elif page == "ℹ️ About":

    st.markdown("""
    <div class='card'>
    <h2>About This Project</h2>
    <p><b>Project:</b> Stock Market Data Analyzer</p>
    <p>This project analyzes stock data using candlestick charts, SMA, EMA, RSI, MACD, volatility, returns, and trading signals.</p>
    <p><b>Tech Stack:</b> Python, Streamlit, Pandas, NumPy, Plotly, yfinance, MySQL-ready backend.</p>
    <p><b>Disclaimer:</b> Educational purpose only. Not financial advice.</p>
    </div>
    """, unsafe_allow_html=True)