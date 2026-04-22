from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.config import DEBUG, LMSTUDIO_BASE_URL, LMSTUDIO_API_KEY, LLM_MODEL, LLM_TEMPERATURE
from app.tools.stock_tool import get_stock_price

# Initialize LLM pointing to local Gemma 4 via LMStudio
llm = ChatOpenAI(
    base_url=LMSTUDIO_BASE_URL,
    api_key=LMSTUDIO_API_KEY,
    model=LLM_MODEL,
    temperature=LLM_TEMPERATURE,
)

# Create tools list
tools = [get_stock_price]

# Create agent using the new API
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are a helpful financial assistant that can look up stock prices.",
    debug=DEBUG,
)

# Simple conversation loop
if __name__ == "__main__":
    print("🤖 Finance Agent Started")
    print("Type 'quit' to exit\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        try:
            # Stream the agent's response
            inputs = {"messages": [{"role": "user", "content": user_input}]}
            
            response = agent.invoke(inputs)
            print(response['messages'][-1].content)    
            print("\n")
            
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")
