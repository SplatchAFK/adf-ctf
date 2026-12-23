import hashlib
import random
import socketserver
import struct
import sys
import time

BOITE = bytes.fromhex("852fe5b8895cbb6fde5303fe99cfb56165ca871a2b541290af224286e9")


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(BOITE, flot)).decode()


class Client(socketserver.StreamRequestHandler):
    def dire(self, texte):
        self.wfile.write((texte + "\n").encode())

    def handle(self):
        debut = time.monotonic()
        self.dire("60 operations, 8 secondes. C'est parti.")
        for _ in range(60):
            a, b, c = random.randint(100, 999), random.randint(3, 99), random.randint(10, 999)
            self.dire(f"{a} * {b} + {c} = ?")
            if self.rfile.readline(50).strip() != str(a * b + c).encode():
                return self.dire("Faux.")
            if time.monotonic() - debut > 8:
                return self.dire("Trop tard.")
        self.dire(drapeau("presse 60"))


class Serveur(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9042
    print(f"Le serveur écoute sur 127.0.0.1:{port}   Ctrl+C pour arrêter.", flush=True)
    try:
        Serveur(("127.0.0.1", port), Client).serve_forever()
    except KeyboardInterrupt:
        pass
