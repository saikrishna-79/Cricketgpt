# backend/graph/router_node.py

def detect_intent(text: str) -> str:
    text = text.lower()

    if any(k in text for k in ["score", "scorecard", "current score"]):
        return "live_score"

    if any(k in text for k in ["stats", "average", "strike rate", "wicket"]):
        return "player_stats"

    if any(k in text for k in ["today", "upcoming", "schedule", "fixture"]):
        return "schedule"

    # Wikipedia RAG cases
    if any(k in text for k in ["explain", "history", "who is", "what is", "about", "why"]):
        return "wiki_rag"

    return "chat"
