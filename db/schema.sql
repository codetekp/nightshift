CREATE TABLE IF NOT EXISTS incidents (
    id             SERIAL PRIMARY KEY,
    fault_type     TEXT NOT NULL,
    target_service TEXT NOT NULL,
    started_at     TIMESTAMPTZ NOT NULL,
    ended_at       TIMESTAMPTZ,
    notes          TEXT
);
