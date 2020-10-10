import json, pandas as pd, os, psycopg2

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "..", "sample_data")

def extract_google_ads():
    path = os.path.join(DATA, "google_ads.json")
    df = pd.read_json(path)
    df.to_csv(os.path.join(DATA, "google_ads.csv"), index=False)
    print(f"Google Ads extracted: {len(df)} rows")

def extract_facebook_ads():
    path = os.path.join(DATA, "facebook_ads.json")
    df = pd.read_json(path)
    df.to_csv(os.path.join(DATA, "facebook_ads.csv"), index=False)
    print(f"Facebook Ads extracted: {len(df)} rows")

def load_postgres():
    conn = psycopg2.connect(
        host="localhost", dbname="ewbc_marketing", user="etl", password="etl"
    )
    cur = conn.cursor()
    for src in ["google_ads", "facebook_ads"]:
        csv_path = os.path.join(DATA, f"{src}.csv")
        df = pd.read_csv(csv_path)
        for _, r in df.iterrows():
            cur.execute(f"""
                INSERT INTO stg_{src} (campaign, date, spend, clicks, impressions)
                VALUES (%s,%s,%s,%s,%s)
            """, (r.campaign, r.date, r.spend, r.clicks, r.impressions))
    conn.commit()
    conn.close()
    print("Data loaded into Postgres staging.")
