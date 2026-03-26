# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Dashboard

```bash
# Install dependencies (first time only)
pip3 install -r requirements.txt

# Run the Streamlit dashboard
streamlit run dashboard.py
# Opens at http://localhost:8501
```

## Architecture

This is a Streamlit web dashboard for analyzing Brazilian stock quotes (VALE3, ITUB4, PETR4) from Yahoo Finance.

**Data flow:** `dashboard.py` → `data_loader.py` (fetches from yfinance) → `charts.py` (builds Plotly figures) → rendered by Streamlit.

- **[dashboard.py](dashboard.py)** — Entry point. Renders sidebar controls (stock selector, date range, chart type), calls data_loader and charts, displays metrics and Plotly figures.
- **[data_loader.py](data_loader.py)** — Fetches OHLCV data via `yfinance.download()` with 1-hour Streamlit cache. Maps friendly names (e.g. `VALE3`) to Yahoo Finance tickers (e.g. `VALE3.SA`).
- **[charts.py](charts.py)** — Pure functions that receive a DataFrame and return `plotly.graph_objects.Figure`. Three chart types: candlestick, line (closing price), and volume bars.

## Key Details

- B3 tickers require the `.SA` suffix for Yahoo Finance (handled in `data_loader.TICKERS`).
- `get_stock_data()` in data_loader is decorated with `@st.cache_data(ttl=3600)` — cache is keyed by ticker + date range.
- Charts use `template="plotly_dark"` and suppress weekend/holiday gaps via `rangebreaks`.
- Always check `if df is None or df.empty` before passing data to chart functions.
