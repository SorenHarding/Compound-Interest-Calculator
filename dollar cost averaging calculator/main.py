import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

ticker = 'AAPL'
start_date = '2017-01-01'
end_date = '2024-01-01'
interval = '3ME'
amount = 500

data = yf.download(ticker, start=start_date, end=end_date)

data = data.dropna()

if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

resampled_data = data.resample(interval).first()

total_investment = 0
total_shares = 0

dca_log = []

for date, row in resampled_data.iterrows():
    price = row['Close']
    total_shares += amount / price
    total_investment += amount
    dca_log.append({
        'Date': date,
        'Price': price,
        'Total Shares': total_shares,
        'Total Investment': total_investment,
        'Portfolio Value': total_shares * price
    })

dca_df = pd.DataFrame(dca_log)

final_portfolio_value = total_shares * data.iloc[-1]['Close']
total_profit = final_portfolio_value - total_investment

print(final_portfolio_value)
print(total_profit)

plt.figure(figsize=(12, 6))
plt.plot(dca_df['Date'], dca_df['Portfolio Value'], label='Portfolio Value')
plt.plot(dca_df['Date'], dca_df['Total Investment'], label='Total Investment')
plt.xlabel('Date')
plt.ylabel('Value ($)')
plt.title(f'Dollar Cost Averaging for {ticker}')
plt.legend()
plt.grid()
plt.show()
