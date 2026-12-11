import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

st.set_page_config(page_title="Stock Trend Analyzer", page_icon="📈", layout="wide")
st.title("Stock Trend Analyzer and Predictor")
st.caption("A small learning project using historical closing prices and a basic machine-learning model.")

DATA_FILE = Path(__file__).parent / "data" / "sample_stock_prices.csv"

uploaded = st.file_uploader("Upload a CSV with Date and Close columns (optional)", type=["csv"])
try:
    raw = pd.read_csv(uploaded) if uploaded is not None else pd.read_csv(DATA_FILE)
    raw["Date"] = pd.to_datetime(raw["Date"])
    raw["Close"] = pd.to_numeric(raw["Close"], errors="coerce")
    raw = raw.dropna(subset=["Date", "Close"]).sort_values("Date").drop_duplicates("Date")
    if len(raw) < 25:
        st.error("Please provide at least 25 valid daily price records.")
        st.stop()
except Exception as exc:
    st.error(f"Could not read the data: {exc}")
    st.stop()

st.info("The included CSV is illustrative sample data, not live market data. This project is for learning and is not investment advice.")

prices = raw.copy()
prices["return_1d"] = prices["Close"].pct_change()
prices["return_5d"] = prices["Close"].pct_change(5)
prices["ma_5"] = prices["Close"].rolling(5).mean()
prices["ma_10"] = prices["Close"].rolling(10).mean()
prices["ma_gap"] = (prices["ma_5"] / prices["ma_10"]) - 1
prices["target"] = (prices["Close"].shift(-1) > prices["Close"]).astype(int)

features = ["return_1d", "return_5d", "ma_gap"]
model_data = prices.dropna(subset=features).copy()
latest_features = model_data[features].iloc[[-1]]
labelled = model_data.iloc[:-1].copy()

if len(labelled) < 20:
    st.error("Not enough usable rows after feature preparation.")
    st.stop()

split = int(len(labelled) * 0.8)
train = labelled.iloc[:split]
test = labelled.iloc[split:]
model = LogisticRegression(max_iter=1000)
model.fit(train[features], train["target"])
test_predictions = model.predict(test[features])
latest_prediction = model.predict(latest_features)[0]
latest_probability = model.predict_proba(latest_features).max()

c1, c2, c3 = st.columns(3)
c1.metric("Latest closing price", f"{raw['Close'].iloc[-1]:.2f}")
c2.metric("Test-set accuracy", f"{accuracy_score(test['target'], test_predictions):.1%}")
c3.metric("Next-session model output", "Upward" if latest_prediction == 1 else "Downward")

st.subheader("Historical closing prices")
fig, ax = plt.subplots()
ax.plot(raw["Date"], raw["Close"], label="Closing price")
ax.set_xlabel("Date")
ax.set_ylabel("Price")
ax.legend()
st.pyplot(fig)

st.subheader("Model details")
st.write(f"Estimated model confidence for the predicted class: **{latest_probability:.1%}**")
st.write("Features used: one-day return, five-day return, and the gap between five-day and ten-day moving averages.")
st.write("The data is split chronologically: earlier observations train the model and later observations are used for a simple test.")
st.caption("A simple logistic-regression demonstration can be inaccurate, especially on real financial markets. Do not use it to make trading decisions.")
