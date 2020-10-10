-- Base schema for 2020 EWBC marketing attribution project
CREATE SCHEMA IF NOT EXISTS public;

CREATE TABLE IF NOT EXISTS stg_google_ads (
  id SERIAL PRIMARY KEY,
  campaign TEXT,
  date DATE,
  spend NUMERIC,
  clicks INT,
  impressions INT,
  fetched_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stg_facebook_ads (
  id SERIAL PRIMARY KEY,
  campaign TEXT,
  date DATE,
  spend NUMERIC,
  clicks INT,
  impressions INT,
  fetched_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS core_crm_leads (
  id SERIAL PRIMARY KEY,
  date DATE,
  campaign TEXT,
  leads INT
);
