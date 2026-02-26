import os
import functools
from flask import (Flask, render_template, jsonify, request,
                   session, redirect, url_for, flash)
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import database

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret-change-in-production')


# ── Auth helper ───────────────────────────────────────────────────────────────

def login_required(f):
    """Decorator: redirect to /login if the user is not authenticated."""
    @functools.wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapper


def current_user():
    """Return the logged-in user dict, or None."""
    uid = session.get('user_id')
    return database.get_user_by_id(uid) if uid else None


# ── Auth routes ───────────────────────────────────────────────────────────────

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = database.get_user_by_username(username)
        if user and check_password_hash(user['password_hash'], password):
            session.clear()
            session['user_id'] = user['id']
            return redirect(url_for('index'))
        flash('Invalid username or password.')

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        confirm  = request.form.get('confirm', '')

        if not username:
            flash('Username is required.')
        elif len(password) < 4:
            flash('Password must be at least 4 characters.')
        elif password != confirm:
            flash('Passwords do not match.')
        else:
            try:
                database.create_user(username, generate_password_hash(password))
                flash('Account created — please log in.')
                return redirect(url_for('login'))
            except sqlite3.IntegrityError:
                flash('That username is already taken.')

    return render_template('register.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


# ── Main page ─────────────────────────────────────────────────────────────────

@app.route('/')
@login_required
def index():
    user = current_user()
    return render_template('index.html', username=user['username'])


# ── Card API ──────────────────────────────────────────────────────────────────

@app.route('/api/card')
@login_required
def get_card():
    """Return the next card.
    - If a session is active, serve the first card in the queue.
    - Otherwise, return a random card (optionally filtered by freq).
    """
    queue = session.get('card_queue')

    if queue:
        card = database.get_card(queue[0])
    else:
        freq = request.args.get('freq', type=int)
        card = database.get_random_card(freq_filter=freq)

    if card is None:
        return jsonify({'error': 'No cards found'}), 404
    return jsonify(card)


@app.route('/api/answer', methods=['POST'])
@login_required
def submit_answer():
    """Check an answer.  Expects JSON: {card_id, answer}.
    Returns: {correct, correct_prep, session_status}
    session_status is None when not in a session, otherwise
    {total, mastered, remaining, complete}.
    """
    data = request.get_json()
    if not data or 'card_id' not in data or 'answer' not in data:
        return jsonify({'error': 'Missing card_id or answer'}), 400

    card = database.get_card(data['card_id'])
    if card is None:
        return jsonify({'error': 'Card not found'}), 404

    correct = (data['answer'] == card['correct_prep'])

    # Update session queue if active
    sess_status = None
    queue = session.get('card_queue')
    if queue is not None:
        if correct:
            # Remove from queue (mastered)
            queue = [cid for cid in queue if cid != card['id']]
        else:
            # Move to back of queue
            queue = [cid for cid in queue if cid != card['id']] + [card['id']]

        session['card_queue'] = queue
        session.modified = True

        total    = session.get('session_total', 0)
        mastered = total - len(queue)
        sess_status = {
            'total':     total,
            'mastered':  mastered,
            'remaining': len(queue),
            'complete':  len(queue) == 0,
        }

    return jsonify({
        'correct':        correct,
        'correct_prep':   card['correct_prep'],
        'session_status': sess_status,
    })


# ── Session management API ────────────────────────────────────────────────────

@app.route('/api/session/start', methods=['POST'])
@login_required
def session_start():
    """Start a new practice session."""
    data  = request.get_json() or {}
    user  = current_user()
    freq  = data.get('freq_pref') or user.get('freq_pref')
    size  = int(data.get('session_size') or user.get('session_size') or 10)

    cards = database.get_cards_for_session(size, freq_filter=freq)
    if not cards:
        return jsonify({'error': 'No cards match that filter.'}), 404

    card_ids = [c['id'] for c in cards]
    session['card_queue']       = card_ids
    session['last_session_ids'] = card_ids
    session['session_total']    = len(cards)
    session.modified = True

    return jsonify({
        'total':     len(cards),
        'mastered':  0,
        'remaining': len(cards),
        'complete':  False,
    })


@app.route('/api/session/redo', methods=['POST'])
@login_required
def session_redo():
    """Restart a session using the same cards as last time, in a new random order."""
    import random
    last_ids = session.get('last_session_ids')
    if not last_ids:
        return jsonify({'error': 'No previous session to redo.'}), 404

    shuffled = last_ids[:]
    random.shuffle(shuffled)

    session['card_queue']    = shuffled
    session['session_total'] = len(shuffled)
    session.modified = True

    return jsonify({
        'total':     len(shuffled),
        'mastered':  0,
        'remaining': len(shuffled),
        'complete':  False,
    })


@app.route('/api/session/status')
@login_required
def session_status():
    queue = session.get('card_queue')
    if queue is None:
        return jsonify({'active': False})
    total    = session.get('session_total', 0)
    mastered = total - len(queue)
    return jsonify({
        'active':    True,
        'total':     total,
        'mastered':  mastered,
        'remaining': len(queue),
        'complete':  len(queue) == 0,
    })


@app.route('/api/session/end', methods=['POST'])
@login_required
def session_end():
    session.pop('card_queue', None)
    session.pop('session_total', None)
    session.modified = True
    return jsonify({'ok': True})


# ── Preferences API ───────────────────────────────────────────────────────────

@app.route('/api/preferences', methods=['GET'])
@login_required
def get_preferences():
    user = current_user()
    return jsonify({
        'freq_pref':    user['freq_pref'],
        'session_size': user['session_size'],
    })


@app.route('/api/preferences', methods=['POST'])
@login_required
def save_user_preferences():
    data         = request.get_json() or {}
    freq_pref    = data.get('freq_pref')      # None = All
    session_size = int(data.get('session_size', 10))
    session_size = max(1, min(50, session_size))

    database.save_preferences(session['user_id'], freq_pref, session_size)
    return jsonify({'ok': True})


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == '__main__':
    # host='0.0.0.0' makes the server reachable from other devices on the LAN
    # (handy when running on a Raspberry Pi)
    app.run(debug=True, host='0.0.0.0', port=5001)
