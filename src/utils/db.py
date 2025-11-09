from sqlalchemy import create_engine, text
import pandas as pd
from .config import DATABASE_URL

engine = create_engine(DATABASE_URL, future=True)

def init_db():
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS stock_prices (
                timestamp TEXT,
                symbol TEXT,
                open REAL,
                high REAL,
                low REAL,
                close REAL,
                volume INTEGER
            )
        """))
        conn.commit()

def insert_rows(df: pd.DataFrame):
    df.to_sql("stock_prices", con=engine, if_exists="append", index=False)

def get_recent(symbol: str, limit: int = 10):
    query = text(f"SELECT * FROM stock_prices WHERE symbol = :symbol ORDER BY timestamp DESC LIMIT {limit}")
    with engine.connect() as conn:
        result = conn.execute(query, {"symbol": symbol})
        return result.fetchall()
