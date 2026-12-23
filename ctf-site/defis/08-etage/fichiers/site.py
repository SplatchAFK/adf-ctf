import base64
import hashlib
import http.server
import sqlite3
import sys
import urllib.parse

BOITE = "331195b3fa7e0d3034bb600b7220fea0afd157e7b58af8997e97a5c433"


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(bytes.fromhex(BOITE), flot)).decode("utf-8", "replace")


def page(titre, corps):
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>{titre}</title>
<style>body{{background:#14121f;color:#e9e4f0;font:17px/1.6 system-ui;max-width:44rem;margin:4rem auto;padding:0 1rem}}a{{color:#8cc8ff}}input,button{{font:inherit;padding:.4rem .7rem;margin:.2rem 0}}code{{color:#f2c14e}}</style></head>
<body><h1>{titre}</h1>{corps}</body></html>"""

FICHIERS = {"public/accueil.txt": "Bienvenue dans la réserve.", "public/horaires.txt": "Fermé depuis 1987."}


def ranger(chemin):
    pile = []
    for morceau in chemin.split("/"):
        if morceau == ".." and pile:
            pile.pop()
        elif morceau not in ("", ".", ".."):
            pile.append(morceau)
    return "/".join(pile)


def repondre(methode, chemin, champs, biscuits, entetes):
    if chemin != "/lire":
        return 200, page("La réserve", '<p><a href="/lire?page=accueil.txt">accueil.txt</a><br><a href="/lire?page=horaires.txt">horaires.txt</a></p>'), {}
    voulu = champs.get("page", "").replace("../", "")
    vrai = ranger("public/" + voulu)
    texte = drapeau(vrai) if vrai == "prive/drapeau.txt" else FICHIERS.get(vrai)
    if texte is None:
        return 404, page("404", f"<p>Introuvable : <code>public/{voulu}</code></p>"), {}
    return 200, page(vrai, f"<p><code>{texte}</code></p>"), {}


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
