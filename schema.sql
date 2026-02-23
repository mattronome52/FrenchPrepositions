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
