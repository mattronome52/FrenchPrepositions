from flask import Flask, render_template, jsonify, request
import database

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/card')
def get_card():
    """Return a random card as JSON.
    Optional query param: freq=1|2|3|4  to filter by verb_freq.
    """
    freq = request.args.get('freq', type=int)
    card = database.get_random_card(freq_filter=freq)
    if card is None:
        return jsonify({'error': 'No cards found'}), 404
    return jsonify(card)


@app.route('/api/answer', methods=['POST'])
def submit_answer():
    """Check an answer.  Expects JSON: {card_id, answer}.
    Returns: {correct, correct_prep}
    """
    data = request.get_json()
    if not data or 'card_id' not in data or 'answer' not in data:
        return jsonify({'error': 'Missing card_id or answer'}), 400

    card = database.get_card(data['card_id'])
    if card is None:
        return jsonify({'error': 'Card not found'}), 404

    correct = (data['answer'] == card['correct_prep'])
    return jsonify({
        'correct': correct,
        'correct_prep': card['correct_prep'],
    })


if __name__ == '__main__':
    # host='0.0.0.0' makes the server reachable from other devices on the LAN
    # (handy when running on a Raspberry Pi)
    app.run(debug=True, host='0.0.0.0', port=5001)
