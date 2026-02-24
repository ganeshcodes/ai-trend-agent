from fastapi import FastAPI
import os
import requests
from requests.exceptions import JSONDecodeError
from qdrant_client import QdrantClient
from agents.research_agent import run_research_agent

app = FastAPI()

OLLAMA_HOST = os.getenv("OLLAMA_HOST")
QDRANT_HOST = os.getenv("QDRANT_HOST")

qdrant = QdrantClient(host=QDRANT_HOST, port=6333)

@app.get("/")
def root():
    return {"status": "AI Trend Agent Running"}

@app.get("/research-agent-test")
def research_agent_test():
    results = run_research_agent()
    return {"status": "Research Agent executed", "results": results}

@app.get("/llm-test")
def llm_test():
    response = requests.post(
        f"{OLLAMA_HOST}/api/chat",
        json={
            "model": "llama3.1:8b",
            "messages": [
                {
                 "role": "user",
                 "content": "Summarize the latest trends in AI and machine learning in 2-3 sentences."
                }
            ]
        }
    )
    return response.text
