import hashlib
import random
import socketserver
import struct
import sys
import time

BOITE = bytes.fromhex("dc7cb85c5e21dc160b5248bbf2a39ddc3c2a2e882713e63b7136cd5638")


def drapeau(cle):
    flot = hashlib.sha256(cle.encode()).digest() * 2
    return bytes(a ^ b for a, b in zip(BOITE, flot)).decode()


class Client(socketserver.StreamRequestHandler):
    def dire(self, texte):
        self.wfile.write((texte + "\n").encode())

    def ecouter(self):
        return self.rfile.readline(200).decode("utf-8", "replace").strip()

    def handle(self):
        mot = "".join(random.choice("abcdefghjkmnpqrstuvwxyz") for _ in range(8))
        self.dire("This is the end of the line. Write BONSOIR.")
        if self.ecouter() != "BONSOIR":
            return self.dire("Rude.")
        self.dire(f"Write RETOUR, a space, then this word backwards: {mot}")
        if self.ecouter() != "RETOUR " + mot[::-1]:
            return self.dire("That is not it.")
        self.dire("Good. Write DRAPEAU.")
        if self.ecouter() == "DRAPEAU":
            self.dire(drapeau("bonsoir"))


class Serveur(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9042
    print(f"The server listens on 127.0.0.1:{port}   Ctrl+C to stop.", flush=True)
    try:
        Serveur(("127.0.0.1", port), Client).serve_forever()
    except KeyboardInterrupt:
        pass
