from langchain.tools import tool
import yfinance as yf

from app.config import STOCK_HISTORY_PERIOD

@tool
def get_stock_price(symbol: str) -> str:
    """
    Useful for retrieving historical stock price data.
    Input should be a stock ticker symbol like TSLA or AAPL.
    Returns recent stock price history.
    """
    stock = yf.Ticker(symbol)
    data = stock.history(period=STOCK_HISTORY_PERIOD)
    return data.tail().to_string()