# ShopPilot Agentic

ShopPilot is an advanced AI-powered personal shopping assistant that helps users discover and research products on Amazon. Built with LangGraph, Langchain, and Groq, it intelligently uses tools to search for products, read reviews, and provide personalized recommendations.

## Features

- **Product Search:** Real-time product search using the Amazon Data API.
- **Review Analysis:** Summarizes real customer reviews to help you make informed decisions.
- **Price & Delivery Estimates:** Provides pricing insights and expected delivery times.
- **Dual Interfaces:**
  - Interactive CLI (`main.py`)
  - RESTful API Backend with FastAPI (`server.py`)
- **Memory Checkpointing:** Retains conversation context for an intuitive shopping experience.

## Tech Stack

- **AI Framework:** [LangGraph](https://python.langchain.com/docs/langgraph) & [Langchain](https://python.langchain.com/)
- **LLM:** [Groq](https://groq.com/) (`llama-3.3-70b-versatile`)
- **Backend API:** [FastAPI](https://fastapi.tiangolo.com/)
- **Data Source:** [Real-Time Amazon Data API (RapidAPI)](https://rapidapi.com/letscrape-6bRBa3Q3O/api/real-time-amazon-data)
- **Frontend:** Vite + React (located in the `frontend/` directory)

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js (for the frontend)
- API Keys:
  - [Groq API Key](https://console.groq.com/keys)
  - [RapidAPI Key](https://rapidapi.com/) (Subscribe to Real-Time Amazon Data API)

### Installation

1. **Clone the repository** (or navigate to your project directory)

2. **Set up the Backend Environment**
   Create a `.env` file in the root directory and add your API keys:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   RAPIDAPI_KEY=your_rapidapi_key_here
   ```

3. **Install Backend Dependencies**
   ```bash
   pip install -r requirements.txt
   # Or install dependencies manually:
   # pip install langgraph langchain-groq fastapi uvicorn requests python-dotenv pydantic
   ```

### Usage

**1. Command Line Interface (CLI)**
To chat with ShopPilot directly in your terminal, run:
```bash
python main.py
```

**2. Start the Backend API Server**
To start the FastAPI server for the frontend to connect to, run:
```bash
python server.py
```
The API will be available at `http://localhost:8000`. You can access the API documentation at `http://localhost:8000/docs`.

**3. Start the Frontend**
Navigate to the frontend directory and run the dev server:
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

- `main.py` - CLI entry point.
- `server.py` - FastAPI backend server.
- `agent/` - Contains the AI agent logic.
  - `shoppilot_brain.py` - The LangGraph agent implementation.
  - `shoppilot_tools.py` - Tool definitions for Amazon API integration.
- `frontend/` - Web user interface.
