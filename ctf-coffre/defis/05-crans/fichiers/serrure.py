import hashlib
import sys

CRANS = ["335189968d7d06d9", "51a7d5c6a8e0d70f", "cfe03653cfa459c0", "78fb6e99c2ac3dd0", "ab64f19bc44c8307", "a81a21d434b64d4c", "3ae4e286bddb836e", "a9bd490440fca209", "7a9b38f04b8d587e", "4be97ba789761036", "a23355ec73a9ba92", "2eecd6c7cbfb44b4"]
BOITE = bytes.fromhex("70724c6ce2a92bde212760a3f755592514c502c77ec76d932b18e879f5")


def crans(mot):
    bons = 0
    while bons < min(len(mot), len(CRANS)) and hashlib.sha256(f"cran{bons + 1}{mot[:bons + 1]}".encode()).hexdigest()[:16] == CRANS[bons]:
        bons += 1
    return bons


def ouvrir(mot):
    flot = hashlib.sha256(mot.encode()).digest()
    return bytes(a ^ b for a, b in zip(BOITE, flot)).decode()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 serrure.py MOT")
    n = crans(sys.argv[1])
    print(ouvrir(sys.argv[1]) if n == len(CRANS) == len(sys.argv[1]) else f"Signes bons depuis le début : {n}")
