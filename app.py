# app.py - Flask-app med innlogging, ny bruker og brukerliste.
import os
import sqlite3 as sql
from flask import Flask, render_template, request
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

# Finn database.db i samme mappe som app.py
DB_PATH = os.path.join(app.root_path, "database.db")


# Forsiden: viser login-skjemaet
@app.route('/')
def index():
    return render_template('index.html')


# Tar imot login-skjemaet og sjekker brukeren mot databasen
@app.route('/login', methods=['POST'])
def login():
    # 'un' og 'pwd' er name-feltene i index.html
    un = request.form['un'].strip()
    pwd = request.form['pwd']

    con = sql.connect(DB_PATH)
    # ? gjør at teksten fra brukeren aldri tolkes som SQL (hindrer SQL-injection)
    row = con.execute("SELECT pwd FROM login WHERE username = ?", (un,)).fetchone()
    con.close()

    # row er None hvis brukeren ikke finnes, ellers er row[0] det hashede passordet
    if row and check_password_hash(row[0], pwd):
        msg = "Bingo! Velkommen, " + un
    else:
        # Samme melding uansett hva som er feil, så ingen kan gjette brukernavn
        msg = "Nope, feil brukernavn eller passord"
    return render_template('result.html', msg=msg)


# Viser skjemaet for å opprette en ny bruker
@app.route('/enternew')
def new_user():
    return render_template('student.html')


# Tar imot skjemaet fra student.html og lagrer den nye brukeren
@app.route('/addrec', methods=['POST'])
def addrec():
    un = request.form['un'].strip()
    pwd = request.form['pwd']

    # JavaScript sjekker også dette, men den sjekken kan slås av i nettleseren
    if not un or not pwd:
        return render_template('result.html', msg="Du må fylle ut begge feltene")

    con = sql.connect(DB_PATH)
    try:
        con.execute(
            "INSERT INTO login (username, pwd) VALUES (?, ?)",
            (un, generate_password_hash(pwd)),
        )
        con.commit()
        msg = "Brukeren " + un + " er opprettet"
    except sql.IntegrityError:
        # Databasen sier nei fordi brukernavnet (PRIMARY KEY) finnes fra før
        msg = "Brukernavnet er allerede i bruk"
    finally:
        con.close()
    return render_template('result.html', msg=msg)


# Viser alle brukernavn. Passordene hentes ikke ut.
@app.route('/list')
def list_users():
    con = sql.connect(DB_PATH)
    con.row_factory = sql.Row  # gjør at vi kan skrive row['username'] i HTML
    rows = con.execute("SELECT username FROM login ORDER BY username").fetchall()
    con.close()
    return render_template('list.html', rows=rows)


if __name__ == "__main__":
    app.run(debug=True)
