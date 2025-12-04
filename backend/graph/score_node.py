# backend/graph/score_node.py
from backend.tools.live_score import search_match, get_live_score

def run_score_node(user_input: str) -> dict:
    """
    Find match id from user input and fetch live score.
    Returns a dict with score fields or a message.
    """
    q = user_input.strip()
    # first try search by match name or team names
    match_candidates = search_match(q)
    if not match_candidates:
        return {"text": "Couldn't find a match matching your query."}

    # pick first candidate
    match = match_candidates[0]
    match_id = match.get("matchId") or match.get("id")
    if not match_id:
        return {"text": "Match found but no match id available."}

    score = get_live_score(match_id)
    if not score:
        return {"text": "Live score data unavailable for this match."}

    return {"match": match, "score": score}
