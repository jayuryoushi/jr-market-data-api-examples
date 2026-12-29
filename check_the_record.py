"""How have JR's calls done lately? Misses included. Needs a free key.

    export JR_API_KEY=your key
    python check_the_record.py
"""
import os

import requests

URL = "https://app.jayuryoushi.pro/api/v1/calls/"

if __name__ == "__main__":
    for market, name in (("NQ", "Nasdaq 100"), ("ES", "S&P 500"), ("GLD", "Gold")):
        r = requests.get(URL + market, params={"days": 30}, headers={"X-API-Key": os.environ["JR_API_KEY"]}, timeout=10)
        r.raise_for_status()
        s = r.json()["data"]["summary_1h"]
        print(f"{name}, last 30 days: {s['right']} right, {s['wrong']} wrong after one hour")
