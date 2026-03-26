import streamlit as st
from datetime import date, timedelta

from data_loader import TICKERS, PERIODOS, get_stock_data, get_date_range
from charts import make_candlestick_chart, make_line_chart, make_volume_chart

st.set_page_config(
    page_title="Dashboard de Ações",
    page_icon="📈",
    layout="wide",
)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("📈 Configurações")
    st.divider()

    acao = st.selectbox("Ação", list(TICKERS.keys()))

    opcoes_periodo = list(PERIODOS.keys()) + ["Personalizado"]
    periodo = st.radio("Período", opcoes_periodo, index=1)

    if periodo == "Personalizado":
        col1, col2 = st.columns(2)
        with col1:
            data_inicio = st.date_input("Início", value=date.today() - timedelta(days=30), max_value=date.today())
        with col2:
            data_fim = st.date_input("Fim", value=date.today(), max_value=date.today())
    else:
        data_inicio, data_fim = get_date_range(periodo)

    tipo_grafico = st.radio("Tipo de gráfico", ["Candlestick", "Linha"])

# ── Conteúdo principal ────────────────────────────────────────────────────────
st.title("Dashboard de Ações Brasileiras")
st.caption(f"Dados de {data_inicio.strftime('%d/%m/%Y')} até {data_fim.strftime('%d/%m/%Y')} · Fonte: Yahoo Finance")
st.divider()

ticker_symbol = TICKERS[acao]

with st.spinner(f"Carregando dados de {acao}..."):
    df = get_stock_data(ticker_symbol, data_inicio, data_fim)

if df is None or df.empty:
    st.error(
        f"Não foi possível carregar os dados de **{acao}** para o período selecionado. "
        "Verifique sua conexão ou tente outro período."
    )
    st.stop()

# Métricas rápidas
preco_atual = df["Close"].iloc[-1]
preco_anterior = df["Close"].iloc[-2] if len(df) > 1 else preco_atual
variacao = preco_atual - preco_anterior
variacao_pct = (variacao / preco_anterior) * 100

col1, col2, col3, col4 = st.columns(4)
col1.metric("Último fechamento", f"R$ {preco_atual:.2f}", f"{variacao:+.2f} ({variacao_pct:+.2f}%)")
col2.metric("Máxima do período", f"R$ {df['High'].max():.2f}")
col3.metric("Mínima do período", f"R$ {df['Low'].min():.2f}")
col4.metric("Volume médio diário", f"{int(df['Volume'].mean()):,}".replace(",", "."))

st.divider()

# Gráfico de preço
if tipo_grafico == "Candlestick":
    fig_preco = make_candlestick_chart(df, acao)
else:
    fig_preco = make_line_chart(df, acao)

st.plotly_chart(fig_preco, width="stretch")

# Gráfico de volume
fig_volume = make_volume_chart(df, acao)
st.plotly_chart(fig_volume, width="stretch")

# Dados brutos
with st.expander("Ver dados brutos"):
    df_exibir = df[["Open", "High", "Low", "Close", "Volume"]].copy()
    df_exibir.index = df_exibir.index.strftime("%d/%m/%Y")
    df_exibir.columns = ["Abertura", "Máxima", "Mínima", "Fechamento", "Volume"]
    df_exibir = df_exibir.sort_index(ascending=False)
    st.dataframe(df_exibir, width="stretch")

st.caption("Dados fornecidos por Yahoo Finance via yfinance. Para fins informativos apenas.")
