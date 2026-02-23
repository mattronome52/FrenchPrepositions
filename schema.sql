CREATE TABLE IF NOT EXISTS cards (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    verb_phrase      TEXT    NOT NULL,
    sentence         TEXT    NOT NULL,
    correct_prep     TEXT    NOT NULL,   -- 'à', 'de', or '' (none)
    translation      TEXT    NOT NULL,
    verb_freq        INTEGER NOT NULL DEFAULT 2
                             CHECK (verb_freq BETWEEN 1 AND 4)
    -- 1 = very frequent, 2 = frequent, 3 = sometimes, 4 = rarely
);

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT    UNIQUE NOT NULL,
    password_hash TEXT    NOT NULL,
    freq_pref     INTEGER DEFAULT NULL   -- NULL = All frequencies
                          CHECK (freq_pref IS NULL OR freq_pref BETWEEN 1 AND 4),
    session_size  INTEGER DEFAULT 10
                          CHECK (session_size BETWEEN 1 AND 50)
);
