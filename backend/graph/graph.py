# backend/graph/graph.py
from backend.graph.router_node import detect_intent
from backend.graph.score_node import run_score_node
from backend.graph.stats_node import run_stats_node
from backend.graph.schedule_node import run_schedule_node
from backend.graph.rag_node import run_wiki_rag
from backend.graph.llm_node import format_with_llm

def handle_query(user_input: str) -> str:
    intent = detect_intent(user_input)

    if intent == "live_score":
        result = run_score_node(user_input)

    elif intent == "player_stats":
        result = run_stats_node(user_input)

    elif intent == "schedule":
        result = run_schedule_node(user_input)

    elif intent == "wiki_rag":
        result = run_wiki_rag(user_input)

    else:
        result = {"answer": "I'm CricketGPT! Ask me anything about cricket!"}

    final = format_with_llm(user_input, intent, result)
    return final
