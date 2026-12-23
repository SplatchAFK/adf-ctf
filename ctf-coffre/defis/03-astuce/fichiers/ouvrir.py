import hashlib
import sys

SEL = b"bff226ef4246"
BOITE = bytes.fromhex("dc44e63bc798ba8c2948ec7078667d22d0df0cacb8e50daa8e6c42b47c")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 40, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py MOT_DE_PASSE")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
