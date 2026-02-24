# app/agents/research_agent.py
from tools.fetch_tools import fetch_all_sources

def run_research_agent():
    """
    Orchestrates fetching AI news/papers, embedding, and storing vectors
    """
    all_items = fetch_all_sources()
    print(f"[Research Agent] Fetched {len(all_items)} items.")
    return all_items

# For standalone testing
if __name__ == "__main__":
    run_research_agent()