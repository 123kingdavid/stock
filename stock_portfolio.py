from cProfile import label

import yfinance as yf
import matplotlib.pyplot as plt

def get_stock_data(symbol, period="1mo"):
    """
    Fetch stock data for the given symbol and time period.
    Default period = 1 month

    """
    stock = yf.Ticker(symbol)
    data = stock.history(period=period)
    return data

def display_portfolio(stocks,periods="1mo"):
    """
    Display current prices and plot stock price charts for multiple stocks.

    """
    plt.figure(figsize=(12,6))

    for symbol in stocks:
        data = get_stock_data(symbol, periods)

        if not data.empty:
            current_price = data["Close"].iloc[-1]
            print(f"📊 {symbol.upper()} Current Price: ${current_price:.2f}")

            # Plot stock trend
            plt.plot(data.index, data["Close"], label=f"{symbol.upper()} Closing Price")
        else:
            print(f"No data found for{symbol.upper()}")

    plt.title(f"Stock Portfolio Price - Last{periods}")
    plt.xlabel("Date")
    plt.ylabel("Price(USD)")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    print("=== Stock Portfolio Tracker ===")
    symbols = input("Enter stock symbols (comma separated, e.g., AAPL, TSLA, MSFT): ").strip()

    # Convert input into list
    stock_list = [s.strip().upper() for s in symbols.split(",")]

    # Display portfolio
    display_portfolio(stock_list)


