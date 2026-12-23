import hashlib
import sys

SEL = b"61eb925f111e"
BOITE = bytes.fromhex("cf49d8307b991a20f52a221be17918d469048bf2e0d11ea0d4e0f2cc30")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 200, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py MOT_DE_PASSE")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
