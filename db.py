# db.py - lager databasen på nytt og legger inn testbrukere.
# Kjøres én gang med: python db.py
# OBS: kjører du filen igjen, slettes brukerne som er opprettet i appen.
import os
import sqlite3
from werkzeug.security import generate_password_hash

# Finn database.db i samme mappe som denne filen
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")

# Testdata: (brukernavn, passord). Bare liksom-passord!
TEST_USERS = [
    ("ola", "test123"),
    ("kari", "flask123"),
]

conn = sqlite3.connect(DB_PATH)
print("Åpnet databasen")

# Fjern en eventuell gammel tabell, slik at vi starter på nytt
conn.execute("DROP TABLE IF EXISTS login")

# PRIMARY KEY gjør at to brukere ikke kan ha samme brukernavn
conn.execute("CREATE TABLE login (username TEXT PRIMARY KEY NOT NULL, pwd TEXT NOT NULL)")
print("Tabellen login er laget")

# Passordene hashes, slik at de ikke ligger i klartekst i databasen
for username, pwd in TEST_USERS:
    conn.execute(
        "INSERT INTO login (username, pwd) VALUES (?, ?)",
        (username, generate_password_hash(pwd)),
    )

conn.commit()
conn.close()
print("Testbrukere er lagt inn")
