-- Intermediate layer joining and aligning ad spend to CRM
DROP VIEW IF EXISTS v_stg_spend_aligned;

CREATE VIEW v_stg_spend_aligned AS
SELECT
  g.date,
  COALESCE(g.campaign, f.campaign) AS campaign,
  COALESCE(g.spend,0)+COALESCE(f.spend,0) AS total_spend,
  COALESCE(g.clicks,0)+COALESCE(f.clicks,0) AS total_clicks
FROM stg_google_ads g
FULL JOIN stg_facebook_ads f
ON g.date=f.date AND g.campaign=f.campaign;
