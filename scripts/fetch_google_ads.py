"""
Simulated daily fetch from Google Ads API (for 2020 demo project).
Back then, production used googleads library, here simplified to static JSON.
"""

import json, pandas as pd, os, datetime

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "sample_data")

def fetch_google_ads():
    """Reads static JSON and adds a 'fetched_at' timestamp."""
    path = os.path.join(DATA, "google_ads.json")
    df = pd.read_json(path)
    df["fetched_at"] = datetime.datetime.now().isoformat(timespec="minutes")
    out = os.path.join(DATA, "google_ads_fetched.csv")
    df.to_csv(out, index=False)
    print(f"Fetched {len(df)} Google Ads rows -> {out}")

if __name__ == "__main__":
    fetch_google_ads()
