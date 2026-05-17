import numpy as np

def run_sma_backtest(df):
    df = df.copy()

    df["position"] = np.where(df["sma20"] > df["sma50"], 1, 0)
    df["strategy_return"] = df["daily_return"] * df["position"].shift(1)
    df["strategy_return"] = df["strategy_return"].fillna(0)

    df["equity_curve"] = (1 + df["strategy_return"]).cumprod()

    total_return = df["equity_curve"].iloc[-1] - 1
    max_drawdown = (df["equity_curve"] / df["equity_curve"].cummax() - 1).min()

    sharpe_ratio = np.sqrt(252) * (
        df["strategy_return"].mean() / (df["strategy_return"].std() + 1e-9)
    )

    return {
        "total_return": total_return,
        "max_drawdown": max_drawdown,
        "sharpe_ratio": sharpe_ratio,
        "equity_curve": df
    }