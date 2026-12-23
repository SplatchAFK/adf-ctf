import hashlib
import sys

SEL = b"e6acb6228741"
BOITE = bytes.fromhex("0d8b65fd6e9d2eb0c5fdbfedeb6d9311dbfe0f7c7145671c87514d710e")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 1000, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py MOT_DE_PASSE")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
