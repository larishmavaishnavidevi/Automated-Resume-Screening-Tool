CREATE TABLE jobs(
id TEXT PRIMARY KEY,
title TEXT, jd_text TEXT, must_have TEXT, nice_to_have TEXT, min_exp_years REAL, location TEXT
);

CREATE TABLE candidates(
id TEXT PRIMARY KEY,
name TEXT, email TEXT, phone TEXT, location TEXT
);

CREATE TABLE resumes(
candidate_id TEXT REFERENCES candidates(id),
source TEXT,
raw_text TEXT,
parsed_json TEXT,
updated_at TIMESTAMPTZ,
PRIMARY KEY(candidate_id)
);

CREATE TABLE features(
candidate_id TEXT REFERENCES candidates(id),
job_id TEXT REFERENCES jobs(id),
sim_embedding REAL,
rule_musthave_hits INT,
rule_musthave_total INT,
years_exp REAL,
gap_penalty REAL,
PRIMARY KEY(candidate_id, job_id)
);

CREATE TABLE rankings(
job_id TEXT, candidate_id TEXT, score REAL, reasons TEXT, created_at TIMESTAMPTZ,
PRIMARY KEY(job_id, candidate_id)
);
