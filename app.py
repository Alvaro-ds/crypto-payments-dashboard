import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(layout="wide")

st.title("Panel de control de infraestructura criptográfica")
st.subheader("XRP vs Bitcoin – Evaluación para pagos interbancarios")

# ---------------------------------------------------
# FUNCIONES BITCOIN
# ---------------------------------------------------

def get_bitcoin_transactions():
    url = "https://api.blockchain.info/charts/n-transactions?timespan=90days&format=json"
    response = requests.get(url)
    data = response.json()
    
    df = pd.DataFrame(data["values"])
    df["date"] = pd.to_datetime(df["x"], unit='s')
    df.rename(columns={"y": "transactions"}, inplace=True)
    
    return df[["date", "transactions"]]

def get_bitcoin_fees():
    url = "https://api.blockchain.info/charts/transaction-fees?timespan=90days&format=json"
    response = requests.get(url)
    data = response.json()
    
    df = pd.DataFrame(data["values"])
    df["date"] = pd.to_datetime(df["x"], unit='s')
    df.rename(columns={"y": "total_fees_btc"}, inplace=True)
    
    return df[["date", "total_fees_btc"]]

def get_market_data(coin_id):
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    params = {"vs_currency": "usd", "days": 90}
    
    response = requests.get(url, params=params)
    data = response.json()
    
    prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
    prices["date"] = pd.to_datetime(prices["timestamp"], unit='ms')
    prices["day"] = prices["date"].dt.date
    
    prices_daily = prices.groupby("day")["price"].mean().reset_index()
    prices_daily.rename(columns={"day": "date"}, inplace=True)
    prices_daily["date"] = pd.to_datetime(prices_daily["date"])
    
    return prices_daily

# ---------------------------------------------------
# CARGA DATOS
# ---------------------------------------------------

btc_tx = get_bitcoin_transactions()
btc_fees = get_bitcoin_fees()
btc_price = get_market_data("bitcoin")
xrp_price = get_market_data("ripple")

btc_merged = pd.merge(btc_fees, btc_tx, on="date")
btc_merged = pd.merge(btc_merged, btc_price, on="date")

btc_merged["avg_fee_btc"] = btc_merged["total_fees_btc"] / btc_merged["transactions"]
btc_merged["avg_fee_usd"] = btc_merged["avg_fee_btc"] * btc_merged["price"]

# XRP estimación
xrp_fee_xrp = 0.00001
xrp_price["avg_fee_usd"] = xrp_fee_xrp * xrp_price["price"]

# ---------------------------------------------------
# CALCULO VOLATILIDAD
# ---------------------------------------------------

btc_mean = btc_merged["avg_fee_usd"].mean()
btc_std = btc_merged["avg_fee_usd"].std()
btc_cv = btc_std / btc_mean

xrp_mean = xrp_price["avg_fee_usd"].mean()
xrp_std = xrp_price["avg_fee_usd"].std()
xrp_cv = xrp_std / xrp_mean

# ---------------------------------------------------
# GRAFICO EVOLUCION FEES
# ---------------------------------------------------

st.subheader("Evolución fee media diaria (USD)")

fig, ax = plt.subplots(figsize=(10,4))

ax.plot(btc_merged["date"], btc_merged["avg_fee_usd"], label="Bitcoin")
ax.plot(xrp_price["date"], xrp_price["avg_fee_usd"], label="XRP")

ax.legend()
ax.set_ylabel("Fee media (USD)")
plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig, use_container_width=True)

# ---------------------------------------------------
# METRICAS ESTABILIDAD
# ---------------------------------------------------

st.subheader("Estabilidad y previsibilidad del coste")

col1, col2 = st.columns(2)

col1.metric("Bitcoin – Media fee USD", f"${btc_mean:.2f}")
col1.metric("Bitcoin – Desviación estándar", f"${btc_std:.2f}")
col1.metric("Bitcoin – Coeficiente variación", f"{btc_cv:.2f}")

col2.metric("XRP – Media fee USD", f"${xrp_mean:.6f}")
col2.metric("XRP – Desviación estándar", f"${xrp_std:.6f}")
col2.metric("XRP – Coeficiente variación", f"{xrp_cv:.6f}")
