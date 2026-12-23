import hashlib
import sys

SEL = b"048b473a19ff"
BOITE = bytes.fromhex("8d393adbbab852529020c960c3ed9a30609b64747b899b8c63cff95ae5")


def essayer(mot):
    masque = hashlib.pbkdf2_hmac("sha256", mot.encode(), SEL, 100, 32)
    contenu = bytes(a ^ b for a, b in zip(BOITE, masque))
    return contenu.decode() if contenu.startswith(b"flag_des_fous") else None


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 ouvrir.py MOT_DE_PASSE")
    print(essayer(sys.argv[1]) or "La porte reste fermée.")
