from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage 
from langchain_groq import ChatGroq



load_dotenv()


max_iterations=4


@tool 
def get_product_price(product_name: str) -> float:
    """
    Get the price of a product.
    """
    print(f"Getting price for product: {product_name}")
    prices={"laptop": 999.99, "headphones": 199.99, "phone": 599.99}
    return prices.get(product_name, 0.0)

@tool 
def apply_discount(price: float, discount_tier: str) -> float:
    """
    Apply a discount to a product price based on its tier.
    """
    print(f"Applying discount for tier: {discount_tier}")
    discount_percentages = {"bronze": 5, "silver": 12, "gold": 23}
    return round(price * (1 - discount_percentages.get(discount_tier, 0) / 100), 2)



def run_agent(question: str):
    tools = [get_product_price, apply_discount]
    tools_dict = {tool.name: tool for tool in tools}
    llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,)
    llm_with_tools = llm.bind_tools(tools)
    print(f"Question:{question}")
    print("="*60)
    from langchain_core.messages import SystemMessage, HumanMessage
    messages = [
        SystemMessage(
            content=(
                "You are a shopping assistant. "
                "You have access to the following tools: "
                + ", ".join([tool.name for tool in tools])
                + ". Strict Rules: "
                "1. Never guess or assume the price of a product. "
                "2. Always use the get_product_price tool to get the price of a product. "
                "3. Only call apply_discount after you have gotten the price. "
                "4. Always use the apply_discount tool to apply a discount to a product price. "
                "5. If you don't know the answer, say 'I don't know'."
            )
        ),
        HumanMessage(content=question)
    ]
    for iterations in range(1, max_iterations + 1):
        ai_message = llm_with_tools.invoke(messages)
        tool_calls=ai_message.tool_calls
        if not tool_calls:
            print(f"final_answer: {ai_message.content}")
            return ai_message.content




def main():
    print("hello from langchain course")
    print()
    result = run_agent("What is the price of a laptop  applying a gold discount?")


if __name__ == "__main__":
    main()