"""
Simulated daily fetch from Facebook Ads API (Marketing API v7 in 2020).
Static JSON to keep demo offline-compatible.
"""

import json, pandas as pd, os, datetime

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "sample_data")

def fetch_facebook_ads():
    """Reads static JSON and timestamps the load."""
    path = os.path.join(DATA, "facebook_ads.json")
    df = pd.read_json(path)
    df["fetched_at"] = datetime.datetime.now().isoformat(timespec="minutes")
    out = os.path.join(DATA, "facebook_ads_fetched.csv")
    df.to_csv(out, index=False)
    print(f"Fetched {len(df)} Facebook Ads rows -> {out}")

if __name__ == "__main__":
    fetch_facebook_ads()
