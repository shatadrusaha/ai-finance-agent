from langchain.tools import tool
import yfinance as yf

from app.config import STOCK_HISTORY_PERIOD

@tool
def get_stock_price(symbol: str) -> str:
    """
    Get recent historical stock price data for a given ticker symbol.

    Use this when the user asks about a stock price, price history, or recent
    performance of a stock. Input must be a valid ticker symbol like AAPL,
    TSLA, or NVDA — not a company name.
    """
    stock = yf.Ticker(symbol)
    data = stock.history(period=STOCK_HISTORY_PERIOD)
    return data.tail().to_string()