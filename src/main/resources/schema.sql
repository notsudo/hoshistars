CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS movies (
    id BIGSERIAL PRIMARY KEY,
    tmdb_id INTEGER UNIQUE,
    title TEXT NOT NULL,
    release_year INTEGER,
    overview TEXT,
    poster_url TEXT,
    runtime_minutes INTEGER,
    embedding vector(384),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

ALTER TABLE movies ADD COLUMN IF NOT EXISTS vote_count INTEGER;
ALTER TABLE movies ADD COLUMN IF NOT EXISTS keywords TEXT;


