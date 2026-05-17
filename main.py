from src.utils import create_folders
from src.database import create_database, create_tables
from src.data_fetcher import fetch_stock_data, save_stock_data
from src.indicators import calculate_indicators, save_indicators, generate_signal
from src.backtest import run_sma_backtest
from src.report_generator import generate_report

create_folders()
create_database()
create_tables()

ticker = "AAPL"
start_date = "2023-01-01"
end_date = "2025-01-01"

df = fetch_stock_data(ticker, start_date, end_date)

if df.empty:
    print("No data found.")
else:
    save_stock_data(ticker, df)

    df = calculate_indicators(df)
    save_indicators(ticker, df)

    signal = generate_signal(df)
    backtest_result = run_sma_backtest(df)

    report = generate_report(ticker, df, signal, backtest_result)

    df.to_csv("data/processed_stock_data.csv", index=False)

    with open("reports/final_report.txt", "w") as file:
        file.write(report)

    print(report)
    print("Project executed successfully.")