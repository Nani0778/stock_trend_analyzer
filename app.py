
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Create the application
st.title("Stock Trend Analyzer")

# Read stock data
data = pd.read_csv("data/sample_stock_prices.csv")

data["Date"] = pd.to_datetime(data["Date"])

# To Calculate price changes
data["change"] = data["Close"].pct_change()

# To Calculate moving average
data["average"] = data["Close"].rolling(5).mean()

# Create target column
data["target"] = (data["Close"].shift(-1) > data["Close"]).astype(int)

# Select useful columns
data = data.dropna()

X = data[["change", "average"]]
y = data["target"]

# Split data into training and testing
split = int(len(data) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Train machine learning model
model = LogisticRegression()
model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, predictions)

st.write("Model Accuracy:", round(accuracy * 100, 2), "%")

# Display stock price graph
st.subheader("Stock Price Graph")

fig, ax = plt.subplots()
ax.plot(data["Date"], data["Close"])
ax.set_xlabel("Date")
ax.set_ylabel("Stock Price")

st.pyplot(fig)

# Predict next-day trend using latest available features
latest_data = data[["change", "average"]].iloc[[-1]]
result = model.predict(latest_data)[0]

if result == 1:
    st.success("Stock trend: Upward")
else:
    st.warning("Stock trend: Downward")
