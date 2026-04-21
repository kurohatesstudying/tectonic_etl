-- This creates the table ONLY if it doesn't already exist
CREATE TABLE IF NOT EXISTS earthquakes (
    id VARCHAR(50) PRIMARY KEY,
    magnitude NUMERIC(5, 2),
    place TEXT,
    time TIMESTAMP,
    updated TIMESTAMP,
    url TEXT
);
