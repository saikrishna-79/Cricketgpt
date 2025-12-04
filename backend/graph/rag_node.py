# backend/graph/rag_node.py
from backend.rag.wikipedia_fetch import fetch_wikipedia_article
from backend.rag.summarize import summarize_with_gemini

def run_wiki_rag(query: str) -> dict:
    content = fetch_wikipedia_article(query)

    if not content:
        return {"wiki_answer": "No Wikipedia data found."}

    summary = summarize_with_gemini(content, query)

    return {"wiki_answer": summary}
