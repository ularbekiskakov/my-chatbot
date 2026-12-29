# my-chatbot

My first AI project in Python: a chatbot and a simple AI agent. The assistant replies in Russian.

## Files
- `bot.py`: console chatbot that saves conversation history
- `agent.py`: LangGraph agent with calculator, web search and current time tools
- `api.py`: FastAPI endpoint `POST /chat` with calculator and web search tools

## Setup
```
pip install openai python-dotenv langchain-openai langgraph ddgs fastapi uvicorn
```
Create a `.env` file:
```
OPENAI_API_KEY=your_key_here
```

## Run
```
python bot.py
python agent.py
uvicorn api:app --reload
```
