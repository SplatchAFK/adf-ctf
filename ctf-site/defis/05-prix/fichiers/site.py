import base64
import hashlib
import http.server
import sqlite3
import sys
import urllib.parse

BOITE = "73e730980f1ca77263351954ed94858ae26ced7b31473c1c3c7d0b802b"


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(bytes.fromhex(BOITE), flot)).decode("utf-8", "replace")


def page(titre, corps):
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<style>body{{background:#14121f;color:#e9e4f0;font:17px/1.6 system-ui;max-width:44rem;margin:4rem auto;padding:0 1rem}}a{{color:#8cc8ff}}input,button{{font:inherit;padding:.4rem .7rem;margin:.2rem 0}}code{{color:#f2c14e}}</style></head>
<body><h1>{titre}</h1>{corps}</body></html>"""

def repondre(methode, chemin, champs, biscuits, entetes):
    if chemin == "/acheter" and methode == "POST":
        try:
            prix = int(champs.get("prix", ""))
        except ValueError:
            return 400, page("400", "<p>?</p>"), {}
        if champs.get("article") == "lampe" and prix <= 10:
            return 200, page("Merci pour votre achat", f"<p>Au fond de la boîte : <code>{drapeau('lampe')}</code></p>"), {}
        return 200, page("Refusé", "<p>Tu n'as que 10 pièces.</p>"), {}
    return 200, page("La lampe du phare", '<p>Prix : 900 pièces. Tu as 10 pièces.</p><form method="post" action="/acheter"><input type="hidden" name="article" value="lampe"><input type="hidden" name="prix" value="900"><button>Acheter</button></form>'), {}


class Site(http.server.BaseHTTPRequestHandler):
    def servir(self, corps=""):
        adresse = urllib.parse.urlsplit(self.path)
        champs = dict(urllib.parse.parse_qsl(adresse.query, keep_blank_values=True))
        champs.update(urllib.parse.parse_qsl(corps, keep_blank_values=True))
        biscuits = dict(p.strip().split("=", 1) for p in self.headers.get("Cookie", "").split(";") if "=" in p)
        code, texte, entetes = repondre(self.command, urllib.parse.unquote(adresse.path), champs, biscuits, self.headers)
        octets = texte.encode()
        self.send_response(code)
        for nom, valeur in {"Content-Type": "text/html; charset=utf-8", "Content-Length": str(len(octets)), **entetes}.items():
            self.send_header(nom, valeur)
        self.end_headers()
        self.wfile.write(octets)

    def do_GET(self):
        self.servir()

    def do_POST(self):
        self.servir(self.rfile.read(int(self.headers.get("Content-Length", 0))).decode())

    def log_message(self, *mots):
        pass


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8042
    print(f"Le site est ouvert : http://localhost:{port}   Ctrl+C pour arrêter.", flush=True)
    try:
        http.server.ThreadingHTTPServer(("127.0.0.1", port), Site).serve_forever()
    except KeyboardInterrupt:
        pass
