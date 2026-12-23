import sqlite3
import sys

if len(sys.argv) != 2:
    sys.exit('Usage : python3 demander.py "SELECT * FROM livres LIMIT 5"')
base = sqlite3.connect("file:bibliotheque.db?mode=ro", uri=True)
try:
    reponse = base.execute(sys.argv[1])
    print(" | ".join(c[0] for c in reponse.description or []))
    for ligne in reponse:
        print(" | ".join("NULL" if v is None else str(v) for v in ligne))
except sqlite3.Error as erreur:
    sys.exit(f"The database says: {erreur}")
