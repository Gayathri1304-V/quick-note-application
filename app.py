from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
conn = sqlite3.connect('notes.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL
)
''')

conn.commit()
conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        note = request.form['note']

        conn = sqlite3.connect('notes.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (note,)
        )

        conn.commit()
        conn.close()

        return redirect('/')

    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes")

    notes = cursor.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)

if __name__ == '__main__':
    app.run(debug=True)