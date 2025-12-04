# backend/rag/wikipedia_fetch.py
import wikipedia

def fetch_wikipedia_article(query: str) -> str:
    """
    Fetch summary + sections from Wikipedia.
    """
    try:
        wikipedia.set_lang("en")
        summary = wikipedia.summary(query, auto_suggest=True, sentences=5)
        page = wikipedia.page(query, auto_suggest=True)
        content = summary + "\n\n" + page.content[:2000]  # limit length
        return content
    except Exception:
        return ""
