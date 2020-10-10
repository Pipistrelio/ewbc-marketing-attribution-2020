"""
Lightweight loader for the 2020 EWBC marketing attribution demo.
Writes Google & Facebook data into Postgres staging schema.
"""

import psycopg2, pandas as pd, os

BASE = os.path.dirname(os.path.dirname(__file__))
DATA = os.path.join(BASE, "sample_data")

def load_to_postgres():
    conn = psycopg2.connect(
        host="localhost", dbname="ewbc_marketing", user="etl", password="etl"
    )
    cur = conn.cursor()

    for src in ["google_ads_fetched", "facebook_ads_fetched"]:
        csv_path = os.path.join(DATA, f"{src}.csv")
        if not os.path.exists(csv_path):
            print(f"⚠️ Skipping {src}: not found.")
            continue

        df = pd.read_csv(csv_path)
        print(f"Loading {len(df)} rows from {src} into Postgres...")

        for _, r in df.iterrows():
            cur.execute(f"""
                INSERT INTO stg_{src.replace('_fetched','')}
                (campaign, date, spend, clicks, impressions, fetched_at)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (r.campaign, r.date, r.spend, r.clicks, r.impressions, r.fetched_at))

    conn.commit()
    conn.close()
    print("✅ Load complete.")

if __name__ == "__main__":
    load_to_postgres()
