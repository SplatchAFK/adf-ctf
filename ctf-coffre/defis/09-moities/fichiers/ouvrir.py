import hashlib
import sys

SEL = b"4ad09cbdf814"
BOITE = bytes.fromhex("c06bb48f30c3a7bc05df440d1e4fd136cc91d78b4aabdb75c1e214d299")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 5000, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py MOT_DE_PASSE")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
