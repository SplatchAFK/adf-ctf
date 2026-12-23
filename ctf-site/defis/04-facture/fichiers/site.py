import base64
import hashlib
import http.server
import sqlite3
import sys
import urllib.parse

BOITE = "daa262917aa64ceb83de7d8bc22c8a1b99fcbc7211082a3640b8cdb371"


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(bytes.fromhex(BOITE), flot)).decode("utf-8", "replace")


def page(titre, corps):
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<style>body{{background:#14121f;color:#e9e4f0;font:17px/1.6 system-ui;max-width:44rem;margin:4rem auto;padding:0 1rem}}a{{color:#8cc8ff}}input,button{{font:inherit;padding:.4rem .7rem;margin:.2rem 0}}code{{color:#f2c14e}}</style></head>
<body><h1>{titre}</h1>{corps}</body></html>"""

def repondre(methode, chemin, champs, biscuits, entetes):
    if chemin != "/facture":
        return 200, page("Ton espace", '<p><a href="/facture?numero=1042">Voir ma facture</a></p>'), {}
    numero = champs.get("numero", "")
    if not numero.isdigit() or not 1000 <= int(numero) <= 1100:
        return 404, page("404", "<p>Cette facture n'existe pas.</p>"), {}
    note = drapeau(numero) if hashlib.sha256(numero.encode()).hexdigest()[:8] == "bcce03f6" else "rien à signaler"
    return 200, page(f"Facture {numero}", f"<p>Total : {int(numero) * 7 % 90 + 9} €<br>Note : <code>{note}</code></p>"), {}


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
