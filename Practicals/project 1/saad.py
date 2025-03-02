import yfinance as yf

# Fetch data for a specific stock
def fetch_stock_data(ticker, start_date, end_date):
    stock_data = yf.download(ticker, start=start_date, end=end_date)
    return stock_data

# Example usage
if __name__ == "__main__":
    ticker = "TSLA"  # Stock ticker for Tesla
    start_date = "2023-01-01"
    end_date = "2023-12-31"
    data = fetch_stock_data(ticker, start_date, end_date)
    print(data.head())  # Display the first few rows
