# backend/tools/utils.py
import re

def clean(text: str):
    return re.sub(r"\s+", " ", text).strip()
