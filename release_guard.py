"""Pause a trading bot around big economic releases. Needs a free key.

    export JR_API_KEY=your key
    python release_guard.py
"""
import os
from datetime import datetime, timedelta, timezone

import requests

URL = "https://app.jayuryoushi.pro/api/v1/calendar/"


def big_release_near(market="NQ", minutes=15):
    """The high-impact release within so many minutes of now, or None. market: NQ, ES or GLD."""
    r = requests.get(URL + market, headers={"X-API-Key": os.environ["JR_API_KEY"]}, timeout=10)
    r.raise_for_status()
    now = datetime.now(timezone.utc)
    for e in r.json()["data"]["events"]:
        at = datetime.fromisoformat(e["at"])
        if e["impact"] == "High" and abs(at - now) <= timedelta(minutes=minutes):
            return e["title"]
    return None


if __name__ == "__main__":
    name = big_release_near()
    print(f"Pause: {name}" if name else "Clear")
