import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
from utils.market_api import fetch_stock_data

st.set_page_config(page_title="Real-Time Stock Dashboard", page_icon="📈", layout="wide")
st.title("📈 Real-Time Stock Market Dashboard")
st.caption("Live/latest market data, charts and financial indicators.")

with st.sidebar:
    st.header("Controls")
    symbol = st.text_input("Stock symbol", "AAPL").upper().strip()
    period = st.selectbox("History", ["1d","5d","1mo","3mo","6mo","1y"], index=2)
    interval = st.selectbox("Interval", ["1m","5m","15m","30m","1h","1d"], index=5)
    if st.button("🔄 Refresh"):
        st.cache_data.clear()
        st.rerun()

if not symbol:
    st.warning("Enter a stock symbol.")
    st.stop()

try:
    df = fetch_stock_data(symbol, period, interval)
except Exception as e:
    st.error(f"Could not load data: {e}")
    st.stop()

if df.empty:
    st.error("No data found. Check the symbol.")
    st.stop()

last = float(df.Close.iloc[-1]); first = float(df.Close.iloc[0])
change = last-first; pct = change/first*100 if first else 0
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Last Price", f"{last:,.2f}", f"{change:,.2f} ({pct:.2f}%)")
c2.metric("Period High", f"{df.High.max():,.2f}")
c3.metric("Period Low", f"{df.Low.min():,.2f}")
c4.metric("Latest Volume", f"{int(df.Volume.iloc[-1]):,}")
c5.metric("Data Points", f"{len(df):,}")

st.subheader(f"{symbol} Price")
fig = go.Figure(go.Candlestick(x=df.index, open=df.Open, high=df.High, low=df.Low, close=df.Close))
fig.update_layout(height=500, xaxis_rangeslider_visible=False, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

a,b = st.columns(2)
with a:
    st.subheader("📊 Volume")
    vf = go.Figure(go.Bar(x=df.index, y=df.Volume))
    vf.update_layout(height=320, template="plotly_white")
    st.plotly_chart(vf, use_container_width=True)
with b:
    st.subheader("📈 Moving Averages")
    m = df.Close.to_frame("Close")
    m["MA20"] = m.Close.rolling(20).mean()
    m["MA50"] = m.Close.rolling(50).mean()
    mf = go.Figure()
    for col in ["Close","MA20","MA50"]:
        mf.add_trace(go.Scatter(x=m.index, y=m[col], name=col))
    mf.update_layout(height=320, template="plotly_white")
    st.plotly_chart(mf, use_container_width=True)

st.subheader("📋 Latest Data")
st.dataframe(df.tail(20).reset_index(), use_container_width=True, hide_index=True)
st.caption(f"Last updated: {datetime.now().strftime('%d %b %Y, %I:%M:%S %p')}")
