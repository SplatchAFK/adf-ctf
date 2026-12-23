import hashlib
import sys

VOULUE = 7351
BOITE = bytes.fromhex("0c6bc8a58a25a42ec9dad233b9bf78ed62f467f7aad2bd56525fd05881")


def empreinte(mot):
    total = 17
    for place, signe in enumerate(mot, 1):
        total = (total * 31 + place * ord(signe)) % 10007
    return total


def ouvrir(mot):
    flot = hashlib.sha256(f"empreinte {empreinte(mot)}".encode()).digest()
    return bytes(a ^ b for a, b in zip(BOITE, flot)).decode()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 coffre.py MOT")
    print(ouvrir(sys.argv[1]) if empreinte(sys.argv[1]) == VOULUE else "Mauvaise empreinte.")
