import datetime as dt
import pandas_datareader as web
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import yfinance as yf

# Define timeframe

start = dt.datetime(2026,1,1)
end = dt.datetime.now()

# Load data

data = web.DataReader('AAPL', 'yahoo', start, end)

# Restructure Data

data = data[['Open','High','Low','Close']]

data.reset_index(inplace = True)
data['Date'] = data['Date'].map(mdates.date2num)

# Visualization

ax = plt.subplot()
ax.xaxis_date()

candlestick_ohlc(ax, data.values)
plt.show()