"""The market in four lines, from JayuRyoushi's free data. No key, no account.

    pip install requests
    python market_now.py
"""
import requests

API = "https://app.jayuryoushi.pro/api/public"


def get(path):
    r = requests.get(f"{API}/{path}", headers={"User-Agent": "jayuryoushi-examples"}, timeout=15)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    for market in ("nq", "es", "gold"):
        d = get(f"bias/{market}")
        print(f"{d['name']}: {d['read']}, conviction {d['conviction']} (as of {d['as_of'][:16]} UTC)")

    risk = get("risk-index")["latest"]
    print(f"Risk appetite: {risk['value']} of 100, {risk['band']} ({risk['date']})")

    fci = get("fci")["latest"]
    print(f"Financial conditions: {fci['value']:+.2f}, {fci['band']} ({fci['date']})")
