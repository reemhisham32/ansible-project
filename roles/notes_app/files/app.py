from flask import Flask, request, render_template
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
DB_FILE = os.path.join(os.path.dirname(__file__), 'notes.db')

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS notes
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  note TEXT NOT NULL,
                  timestamp TEXT NOT NULL)''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    if request.method == 'POST':
        note = request.form.get('note')
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        c.execute('INSERT INTO notes (note, timestamp) VALUES (?, ?)', (note, timestamp))
        conn.commit()
    c.execute('SELECT note, timestamp FROM notes ORDER BY id DESC')
    notes = c.fetchall()
    conn.close()
    return render_template('index.html', notes=notes)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=80)

