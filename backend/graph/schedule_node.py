# backend/graph/schedule_node.py
from backend.tools.schedule import get_today_matches

def run_schedule_node(user_input: str) -> dict:
    """
    If user asks for schedule today or upcoming.
    """
    t = user_input.lower()
    if "today" in t or "now" in t:
        matches = get_today_matches()
    else:
        # allow "upcoming" or "next"
        matches = get_today_matches()  # minimal approach
    if not matches:
        return {"text": "No scheduled matches found."}
    return {"matches": matches}
