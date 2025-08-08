import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd
ticker = "AAPL"
stock = yf.Ticker(ticker)
history = stock.history(period ="10d")
print(history)

closing_prices = history["Close"]
print("Closing prices:\n", closing_prices)

average_close = closing_prices.mean()
print("Average closing price over 10 days: ", round(average_close, 2))

daily_returns = closing_prices.pct_change()
print("Daily returns (%): \n", daily_returns*100)

closing_prices.plot(title=f"{ticker} Closing prices (Last 10 days)")

plt.xlabel("Date")
plt.ylabel("Prices ($)")
plt.grid(True)
plt.show()

sma_3 = closing_prices.rolling(window=3).mean()
print("3 day Simple Moving Average: \n", sma_3)

closing_prices.plot(label = "Close price")
sma_3.plot(label ="3-Day SMA")

plt.title(f"{ticker} Price VS 3-Day SMA")
plt.xlabel("Date")
plt.ylabel("Price ($)")
plt.legend()
plt.grid(True)
plt.show()

signals = []
for price, sma in zip(closing_prices, sma_3):
  if pd.isna(sma):
    signals.append("Hold")
  elif price > sma:
    signals.append("Buy")
  elif price < sma:
    signals.append("Sell")
  else:
    signals.append("Hold")
print("Buy/Sell/Hold singals: \n", signals)
history["Signal"]= signals
print(history[["Close", "Signal"]])