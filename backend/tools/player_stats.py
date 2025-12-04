# backend/tools/player_stats.py
import requests
from backend.tools.live_score import search_match

def get_player_profile(name: str):
    items = search_match(name)
    if not items: return {}

    pid = items[0].get("id")
    if not pid: return {}

    r = requests.get(f"https://www.cricbuzz.com/api/cricket-player/{pid}")
    if r.status_code != 200: return {}

    return r.json()
