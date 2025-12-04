# backend/tools/schedule.py
import requests

def get_today_matches():
    try:
        r = requests.get("https://www.cricbuzz.com/api/cricket-match/live")
        if r.status_code != 200:
            return []
        return r.json()
    except:
        return []
