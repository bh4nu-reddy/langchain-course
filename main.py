import os
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
#from tavily import TavilyClient
from langchain_tavily import TavilySearch

#tavily = TavilyClient()


# @tool
# def search(query: str) -> str:
#     """
#     Tool that searches over internet
#     Args: 
#         query: The query to search for.
#     Returns: 
#         Search result from the internet. 
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)

llm = ChatOpenAI(model="gpt-5-nano")
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from LangChain Search Agent")
    response = agent.invoke({"messages":HumanMessage(content="What is the weather in Tokyo?")})
    print(response)

if __name__ == "__main__":
    main()
