from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch


load_dotenv()


tools = [TavilySearch()]

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
)

agent = create_agent(
    model=llm,
    tools=tools,)


def main():
    print("hello from langchain course")

    result = agent.invoke({
        "messages": [HumanMessage(content="search for 3 job postigs for ai engineer using langchain in the bay area on linkedin and list their details")],
    })

    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()