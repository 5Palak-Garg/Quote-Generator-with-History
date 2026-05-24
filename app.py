from flask import Flask, render_template, jsonify
import sqlite3
import requests

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')


# Fetch random quote and save to DB
@app.route('/get_quote')
def get_quote():
    response = requests.get("https://api.quotable.io/random")
    data = response.json()

    quote = data['content']
    author = data['author']

    # Save to database
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "quote": quote,
        "author": author
    })


# Get quote history
@app.route('/history')
def history():
    conn = sqlite3.connect('quotes.db')
    c = conn.cursor()

    c.execute("SELECT quote, author FROM quotes ORDER BY id DESC")
    rows = c.fetchall()

    conn.close()

    return jsonify(rows)


if __name__ == '__main__':
    app.run(debug=True)