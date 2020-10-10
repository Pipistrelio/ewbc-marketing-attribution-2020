CREATE OR REPLACE VIEW core_attribution AS
SELECT
  g.date::date,
  g.campaign,
  COALESCE(g.spend,0) + COALESCE(f.spend,0) AS total_spend,
  COALESCE(g.clicks,0) + COALESCE(f.clicks,0) AS total_clicks,
  c.leads,
  ROUND(COALESCE(c.leads,0)::numeric / NULLIF(COALESCE(g.clicks,0)+COALESCE(f.clicks,0),0), 4) AS ctr,
  ROUND(COALESCE(c.leads,0)::numeric / NULLIF(COALESCE(g.spend,0)+COALESCE(f.spend,0),0), 4) AS cpl
FROM stg_google_ads g
LEFT JOIN stg_facebook_ads f ON g.date=f.date AND g.campaign=f.campaign
LEFT JOIN core_crm_leads c ON c.date=g.date AND c.campaign=g.campaign;

