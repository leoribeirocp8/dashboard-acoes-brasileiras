import yfinance as yf
import streamlit as st
from datetime import date, timedelta

TICKERS = {
    "VALE3": "VALE3.SA",
    "ITUB4": "ITUB4.SA",
    "PETR4": "PETR4.SA",
}

PERIODOS = {
    "1 Semana": 7,
    "1 Mês": 30,
    "3 Meses": 90,
    "1 Ano": 365,
}


@st.cache_data(ttl=3600)
def get_stock_data(ticker_symbol: str, start: date, end: date):
    try:
        df = yf.download(ticker_symbol, start=start, end=end, progress=False, auto_adjust=True)
        if df.empty:
            return None
        # Flatten MultiIndex columns if present
        if isinstance(df.columns, type(df.columns)) and hasattr(df.columns, 'levels'):
            df.columns = df.columns.get_level_values(0)
        df.index = df.index.tz_localize(None)
        return df
    except Exception:
        return None


def get_date_range(periodo: str):
    hoje = date.today()
    if periodo in PERIODOS:
        inicio = hoje - timedelta(days=PERIODOS[periodo])
    else:
        inicio = hoje - timedelta(days=30)
    return inicio, hoje
