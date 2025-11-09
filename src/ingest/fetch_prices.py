import yfinance as yf
import pandas as pd
from datetime import datetime
from src.utils.db import insert_rows, init_db

# List of tickers to track
TICKERS = ["AAPL", "TSLA", "^GSPC"]  # Apple, Tesla, S&P500

def fetch_latest():
    """Fetch the latest market data for defined tickers."""
    all_data = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for symbol in TICKERS:
        try:
            ticker = yf.Ticker(symbol)
            df = ticker.history(period="1d", interval="1m")  # 1-minute candles for today
            if df.empty:
                print(f"No data for {symbol} yet today.")
                continue

            latest = df.tail(1).reset_index()
            latest["symbol"] = symbol
            latest.rename(
                columns={
                    "Datetime": "timestamp",
                    "Open": "open",
                    "High": "high",
                    "Low": "low",
                    "Close": "close",
                    "Volume": "volume",
                },
                inplace=True,
            )
            latest["timestamp"] = latest["timestamp"].astype(str)
            all_data.append(latest[["timestamp", "symbol", "open", "high", "low", "close", "volume"]])

        except Exception as e:
            print(f"⚠️  Error fetching {symbol}: {e}")

    if all_data:
        df_final = pd.concat(all_data)
        insert_rows(df_final)
        print(f"✅ Inserted {len(df_final)} rows at {now}.")
    else:
        print("⚠️  No data inserted.")

if __name__ == "__main__":
    init_db()
    fetch_latest()
