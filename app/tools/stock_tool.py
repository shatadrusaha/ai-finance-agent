from langchain.tools import tool
import yfinance as yf

@tool
def get_stock_price(symbol: str) -> str:
    """
    Useful for retrieving historical stock price data.
    Input should be a stock ticker symbol like TSLA or AAPL.
    Returns recent stock price history.
    """
    stock = yf.Ticker(symbol)
    data = stock.history(period="6mo")
    return data.tail().to_string()