import hashlib
import random
import socketserver
import struct
import sys
import time

BOITE = bytes.fromhex("8ac92fda77be07779b476bc8159d1eb374901eb71a0e050bb08b6e6404")


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(BOITE, flot)).decode()


class Client(socketserver.StreamRequestHandler):
    def envoyer(self, genre, contenu):
        corps = bytes([genre]) + contenu
        self.wfile.write(struct.pack(">H", len(corps)) + corps + bytes([sum(corps) % 256]))

    def handle(self):
        while len(taille := self.rfile.read(2)) == 2:
            corps = self.rfile.read(struct.unpack(">H", taille)[0])
            controle = self.rfile.read(1)
            if not corps or controle != bytes([sum(corps) % 256]):
                return self.envoyer(9, "contrôle faux".encode())
            if corps == b"\x01":
                self.envoyer(1, b"ici")
            elif corps[0] == 2 and len(corps) == 2 and 1 <= corps[1] <= 5:
                self.envoyer(2, drapeau("octets")[corps[1] * 6 - 6:corps[1] * 6].encode())
            else:
                self.envoyer(9, "genre inconnu".encode())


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
