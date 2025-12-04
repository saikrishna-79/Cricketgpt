# backend/graph/stats_node.py
from backend.tools.player_stats import get_player_profile

def run_stats_node(user_input: str) -> dict:
    """
    Extract player name and fetch stats.
    Very simple name extraction: we'll assume the user input contains the player name.
    """
    # naive: strip words like "stats of", "give", etc.
    t = user_input.lower()
    for phrase in ["player stats", "stats of", "stats for", "give stats for", "give me stats for", "what is", "tell me about"]:
        t = t.replace(phrase, "")
    player_name = t.strip().title()
    if not player_name:
        return {"text": "I couldn't detect the player's name. Try 'Stats of Virat Kohli'."}

    profile = get_player_profile(player_name)
    if not profile:
        return {"text": f"Couldn't find stats for '{player_name}'."}
    return {"player": profile}
