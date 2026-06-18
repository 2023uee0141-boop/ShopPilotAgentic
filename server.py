import os
import sys
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# Ensure we can import agent modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agent.shoppilot_brain import ShoppilotBrain

# Load environment variables
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

logging.basicConfig(level=logging.WARNING, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="ShopPilot API", description="Backend for ShopPilot Agent")

# Allow CORS for local frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Brain
try:
    brain = ShoppilotBrain()
    print("ShopPilot Brain initialized successfully.")
except Exception as e:
    print(f"Failed to initialize ShopPilot: {e}")
    brain = None

class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default_thread"

class ChatResponse(BaseModel):
    response: str

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not brain:
        raise HTTPException(status_code=500, detail="Agent failed to initialize. Check API keys.")
    
    try:
        # Run the LangGraph agent
        result = brain.run(request.message, thread_id=request.thread_id)
        
        # The last message in the state is the AI's response
        ai_message = result["messages"][-1].content
        return ChatResponse(response=ai_message)
    except Exception as e:
        logger.error(f"Error during chat processing: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
