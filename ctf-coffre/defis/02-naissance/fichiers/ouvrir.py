import hashlib
import sys

SEL = b"3f59f0aac072"
BOITE = bytes.fromhex("7e975c64cd7d494b07497dd3c0d68eabf16b52e7e0b3ed144f2fb6a1d9")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 50, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py JJMMAAAA")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
