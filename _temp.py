from langchain.tools import tool
import yfinance as yf
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

@tool
def get_stock_price(symbol: str) -> str:
    """
    Useful for retrieving historical stock price data.
    Input should be a stock ticker symbol like TSLA or AAPL.
    Returns recent stock price history.
    """
    stock = yf.Ticker(symbol)
    data = stock.history(period="1y")
    return data.tail().to_string()

# Initialize LLM pointing to local Gemma 4 via LMStudio
llm = ChatOpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio",
    model="gemma-4-e4b",
    temperature=0.7,
)

# Create tools list
tools = [get_stock_price]

# Create agent using the new API
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful financial assistant that can look up stock prices.",
    # debug=True,  # Shows reasoning
)

user_input = "What's the stock price for NVDA?"
inputs = {"messages": [{"role": "user", "content": user_input}]}

"""
    Enable `debug=True` in the agent to see reasoning steps and tool calls in the stream output.
"""
for chunk in agent.stream(inputs, stream_mode="updates"):
    print(chunk)
    print(f"\n{'=='*50}\n")

response = agent.invoke(inputs)
print(response['messages'][-1].content)