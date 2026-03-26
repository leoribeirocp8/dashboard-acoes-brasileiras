import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

RANGE_BREAKS = [dict(bounds=["sat", "mon"])]


def _cores_volume(df: pd.DataFrame):
    return ["#26a69a" if row["Close"] >= row["Open"] else "#ef5350" for _, row in df.iterrows()]


def make_candlestick_chart(df: pd.DataFrame, nome: str) -> go.Figure:
    fig = go.Figure(
        go.Candlestick(
            x=df.index,
            open=df["Open"],
            high=df["High"],
            low=df["Low"],
            close=df["Close"],
            name=nome,
            increasing_line_color="#26a69a",
            decreasing_line_color="#ef5350",
        )
    )
    fig.update_layout(
        title=f"{nome} — Candlestick",
        yaxis_title="Preço (R$)",
        xaxis_title="Data",
        template="plotly_dark",
        xaxis_rangeslider_visible=False,
        height=480,
    )
    fig.update_xaxes(rangebreaks=RANGE_BREAKS)
    return fig


def make_line_chart(df: pd.DataFrame, nome: str) -> go.Figure:
    fig = go.Figure(
        go.Scatter(
            x=df.index,
            y=df["Close"],
            mode="lines",
            name=nome,
            line=dict(color="#42a5f5", width=2),
        )
    )
    fig.update_layout(
        title=f"{nome} — Preço de Fechamento",
        yaxis_title="Preço (R$)",
        xaxis_title="Data",
        template="plotly_dark",
        height=480,
    )
    fig.update_xaxes(rangebreaks=RANGE_BREAKS)
    return fig


def make_volume_chart(df: pd.DataFrame, nome: str) -> go.Figure:
    cores = _cores_volume(df)
    fig = go.Figure(
        go.Bar(
            x=df.index,
            y=df["Volume"],
            name="Volume",
            marker_color=cores,
        )
    )
    fig.update_layout(
        title=f"{nome} — Volume",
        yaxis_title="Volume",
        xaxis_title="Data",
        template="plotly_dark",
        height=280,
    )
    fig.update_xaxes(rangebreaks=RANGE_BREAKS)
    return fig
