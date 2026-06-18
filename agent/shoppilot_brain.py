import os
import logging
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_groq import ChatGroq

from agent.shoppilot_tools import (
    search_products,
    get_product_reviews,
    get_price_comparison,
    get_delivery_estimate
)

logger = logging.getLogger(__name__)

class ShoppilotBrain:
    def __init__(self):
        groq_key = os.environ.get("GROQ_API_KEY")
        if not groq_key:
            raise ValueError("GROQ_API_KEY environment variable not found. Please set it in .env")
        
        # Using a fast, high-quality Groq model
        self.llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile", api_key=groq_key)
        
        tools = [
            search_products,
            get_product_reviews,
            get_price_comparison,
            get_delivery_estimate
        ]
        
        system_message = (
            "You are ShopPilot, an advanced personal shopping assistant. "
            "You have access to tools to search Amazon, get reviews, price comparisons, and delivery estimates. "
            "When a user asks for a product recommendation, you should:\n"
            "1. Search for products matching their criteria (budget, rating).\n"
            "2. Fetch reviews, prices, and delivery estimates for the top candidates.\n"
            "3. Synthesize the information and provide a top recommendation along with the reasons.\n"
            "Be concise but informative. ALWAYS format URLs as clickable Markdown links (e.g., [Amazon Link](https://amazon.in/dp/...))."
        )
        
        # Integrate Memory Checkpointer
        self.memory = MemorySaver()
        
        # create_react_agent acts as a dynamic Supervisor/Router and handles tool calling loop automatically
        self.workflow = create_react_agent(
            self.llm,
            tools=tools,
            prompt=system_message,
            checkpointer=self.memory
        )

    def run(self, query: str, thread_id: str = "default_thread"):
        config = {"configurable": {"thread_id": thread_id}}
        inputs = {"messages": [("user", query)]}
        return self.workflow.invoke(inputs, config=config)
