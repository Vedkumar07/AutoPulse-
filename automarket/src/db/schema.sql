-- Schema for automarket demo
CREATE TABLE IF NOT EXISTS makes (
    make_id INTEGER PRIMARY KEY,
    make_name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS models (
    model_id INTEGER PRIMARY KEY AUTOINCREMENT,
    make_id INTEGER NOT NULL,
    model_name TEXT NOT NULL,
    FOREIGN KEY(make_id) REFERENCES makes(make_id)
);
