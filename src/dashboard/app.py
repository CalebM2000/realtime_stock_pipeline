# ================================================
# Real-Time Stock Analytics Dashboard
# ================================================

# --- Fix for Streamlit import path issues ---
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

# --- Imports ---
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from src.utils.config import DATABASE_URL

# --- Streamlit page setup ---
st.set_page_config(page_title="📈 Real-Time Stock Dashboard", layout="wide")

# --- Connect to local database ---
engine = create_engine(DATABASE_URL)

# --- Sidebar controls ---
st.sidebar.header("Select Symbol")
symbols = ["AAPL", "TSLA", "^GSPC"]
symbol = st.sidebar.selectbox("Choose a stock:", symbols)

# --- Load data from database ---
query = f"""
SELECT * FROM stock_prices
WHERE symbol = '{symbol}'
ORDER BY timestamp DESC
LIMIT 100
"""
df = pd.read_sql(query, con=engine)
df = df.sort_values("timestamp")

# --- Main title ---
st.title("📊 Real-Time Stock Analytics Dashboard")
st.caption("Live data from Yahoo Finance, stored locally with SQLite and visualized with Streamlit")

# --- Conditional display ---
if df.empty:
    st.warning("No data available yet. Run the fetch_prices script to load recent prices.")
else:
    latest = df.iloc[-1]

    # --- Summary metrics ---
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Symbol", symbol)
    col2.metric("Last Price", f"${latest['close']:.2f}")
    col3.metric("Open", f"${latest['open']:.2f}")
    col4.metric("High", f"${latest['high']:.2f}")
    col5.metric("Low", f"${latest['low']:.2f}")

    # --- Price line chart ---
    st.subheader("Price Trend (Last 100 Minutes)")
    st.line_chart(df.set_index("timestamp")["close"], height=350)

    # --- Volume bar chart ---
    st.subheader("Trading Volume")
    st.bar_chart(df.set_index("timestamp")["volume"], height=200)
