import os
import logging
from dotenv import load_dotenv

import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.shoppilot_brain import ShoppilotBrain

logging.basicConfig(level=logging.WARNING, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

def main():
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    load_dotenv(env_path)
    
    if not os.environ.get("GROQ_API_KEY"):
        print("Please set GROQ_API_KEY in the .env file.")
        return

    print("Initializing ShopPilot Brain...")
    try:
        brain = ShoppilotBrain()
    except Exception as e:
        print(f"Failed to initialize ShopPilot: {e}")
        return

    print("\n" + "="*50)
    print("Welcome to ShopPilot, your Advanced AI Shopping Assistant!")
    print("Type 'quit' or 'exit' to end the conversation.")
    print("="*50 + "\n")

    thread_id = "user_session_1"

    while True:
        try:
            user_input = input("\nYou: ")
            if user_input.lower() in ['quit', 'exit']:
                print("\nShopPilot: Thanks for shopping with me! Goodbye.")
                break
            
            if not user_input.strip():
                continue

            print("\nShopPilot is thinking... (this may take a few seconds as tools are called)\n")
            
            result = brain.run(user_input, thread_id=thread_id)
            
            # The last message in the state is the AI's response
            ai_message = result["messages"][-1]
            print(f"ShopPilot: {ai_message.content}")

        except KeyboardInterrupt:
            print("\nShopPilot: Goodbye.")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
