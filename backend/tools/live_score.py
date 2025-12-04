# backend/tools/live_score.py
import requests

CRICBUZZ = "https://www.cricbuzz.com"

def search_match(query: str):
    try:
        r = requests.get(f"{CRICBUZZ}/api/cricket-match/live")
        if r.status_code != 200:
            return []

        matches = r.json()
        query = query.lower()

        return [m for m in matches if query in str(m).lower()]
    except:
        return []

def get_live_score(match_id: str):
    try:
        r = requests.get(f"{CRICBUZZ}/api/cricket-match/{match_id}/scorecard")
        if r.status_code != 200: return {}
        return r.json()
    except:
        return {}
