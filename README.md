# Real-Time Stock Market Dashboard

## Run
```text
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open the URL shown by Streamlit, normally http://localhost:8501.

## Features
- Latest/live market data
- Candlestick chart
- Price change and percentage
- Period high/low
- Volume chart
- MA20 and MA50
- Data table
- US and Yahoo Finance symbols such as AAPL, MSFT, TSLA, RELIANCE.NS and TCS.NS

## Important
This uses a public Yahoo Finance chart endpoint. Data timing/availability is not guaranteed as a professional low-latency trading feed. For production, use a licensed market-data API and follow its terms.
