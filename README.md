# 📈 Real-Time Stock Analytics Pipeline

### Overview
A full end-to-end data engineering project that streams live stock market data (Apple, Tesla, and S&P 500) into a local warehouse and visualizes it in real time using Streamlit.

**Key Features**
- 🧩 Automated ETL pipeline  
- 💾 Local SQLite warehouse (PostgreSQL-ready)  
- ⚡ Live stock data ingestion via Yahoo Finance (`yfinance`)  
- 📊 Interactive dashboard for price and volume analytics  
- 🔁 Easily extendable to cloud deployment (AWS/GCP + Airflow)

---

### 🏗️ Tech Stack
| Layer | Tools |
|-------|-------|
| Ingestion | Python · yfinance · pandas |
| Transformation | pandas · numpy |
| Storage | SQLite (via SQLAlchemy) |
| Visualization | Streamlit |
| Orchestration (optional) | cron or Airflow |
| Deployment | Local / Streamlit Cloud |

---

### 🚀 How to Run Locally
```bash
git clone https://github.com/<your-username>/realtime_stock_pipeline.git
cd realtime_stock_pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Fetch live stock data
python -m src.ingest.fetch_prices

# Launch dashboard
streamlit run src/dashboard/app.py
