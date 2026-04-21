from langchain_openai import ChatOpenAI
# from pprint import pprint

model = ChatOpenAI(
    base_url="http://192.168.1.104:1234/v1",
    api_key="lm-studio",
    model="gemma-4-e4b",
)

response = model.invoke("What is the capital of France?")
response.pretty_print()
