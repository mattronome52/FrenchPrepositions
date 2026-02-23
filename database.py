import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'flashcards.db')
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), 'schema.sql')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    with open(SCHEMA_PATH) as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def get_random_card(freq_filter=None):
    conn = get_db()
    try:
        if freq_filter:
            row = conn.execute(
                'SELECT * FROM cards WHERE verb_freq = ? ORDER BY RANDOM() LIMIT 1',
                (freq_filter,)
            ).fetchone()
        else:
            row = conn.execute(
                'SELECT * FROM cards ORDER BY RANDOM() LIMIT 1'
            ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_card(card_id):
    conn = get_db()
    try:
        row = conn.execute('SELECT * FROM cards WHERE id = ?', (card_id,)).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def card_count():
    conn = get_db()
    try:
        row = conn.execute('SELECT COUNT(*) as n FROM cards').fetchone()
        return row['n']
    finally:
        conn.close()


# ── User helpers ─────────────────────────────────────────────────────────────

def create_user(username, password_hash):
    """Insert a new user. Raises sqlite3.IntegrityError if username is taken."""
    conn = get_db()
    try:
        cursor = conn.execute(
            'INSERT INTO users (username, password_hash) VALUES (?, ?)',
            (username, password_hash)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_user_by_username(username):
    conn = get_db()
    try:
        row = conn.execute(
            'SELECT * FROM users WHERE username = ?', (username,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_user_by_id(user_id):
    conn = get_db()
    try:
        row = conn.execute(
            'SELECT * FROM users WHERE id = ?', (user_id,)
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def save_preferences(user_id, freq_pref, session_size):
    """Persist a user's frequency preference and session size."""
    conn = get_db()
    try:
        conn.execute(
            'UPDATE users SET freq_pref = ?, session_size = ? WHERE id = ?',
            (freq_pref, session_size, user_id)
        )
        conn.commit()
    finally:
        conn.close()


# ── Session card pool ─────────────────────────────────────────────────────────

def get_cards_for_session(n, freq_filter=None):
    """Return up to n randomly-chosen cards (as dicts) for a practice session."""
    conn = get_db()
    try:
        if freq_filter:
            rows = conn.execute(
                'SELECT * FROM cards WHERE verb_freq = ? ORDER BY RANDOM() LIMIT ?',
                (freq_filter, n)
            ).fetchall()
        else:
            rows = conn.execute(
                'SELECT * FROM cards ORDER BY RANDOM() LIMIT ?', (n,)
            ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
