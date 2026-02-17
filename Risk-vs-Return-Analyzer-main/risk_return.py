import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Get user input for stock tickers
print("Enter stock tickers separated by commas (e.g., AAPL, MSFT, TSLA):")
tickers = input().replace(' ', '').split(',')

returns = []
volatilities = []
labels = []

for ticker in tickers:
    # Fetch historical data (last 1 year)
    data = yf.download(ticker, period="1y")
    if data.empty:
        print(f"No data found for {ticker}. Skipping.")
        continue
    # Handle multi-index DataFrame if present
    if isinstance(data.columns, pd.MultiIndex):
        # Use 'Close' price from first level
        close_col = ('Close', ticker)
        if close_col in data.columns:
            price = data[close_col]
        else:
            print(f"No Close price found for {ticker}. Skipping.")
            continue
    else:
        # Use 'Adj Close' or 'Close' if available
        if 'Adj Close' in data.columns:
            price = data['Adj Close']
        elif 'Close' in data.columns:
            price = data['Close']
        else:
            print(f"No Close price found for {ticker}. Skipping.")
            continue
    # Calculate daily returns
    daily_returns = price.pct_change().dropna()
    avg_return = daily_returns.mean()
    volatility = daily_returns.std()
    returns.append(avg_return)
    volatilities.append(volatility)
    labels.append(ticker)
    print(f"{ticker}: Avg Return = {avg_return:.4f}, Volatility = {volatility:.4f}")

# Plot Risk vs Return
plt.figure(figsize=(8,6))
plt.scatter(volatilities, returns)

# Label each point
for i, label in enumerate(labels):
    plt.text(volatilities[i], returns[i], label, fontsize=9, ha='right')

plt.xlabel('Risk (Volatility)')
plt.ylabel('Return (Average Daily Return)')
plt.title('Risk vs Return Analyzer')
plt.grid(True)
plt.tight_layout()
plt.show()
