import hashlib
import sys

SEL = "95d9e3213ba98330"
BOITE = bytes.fromhex("c5cfa0d395e1d6cd28112f7153dfcc034117e95697e65b6a28de50be50")


def ouvrir(reponse):
    propre = " ".join(reponse.lower().split()).rstrip(" .")
    masque = hashlib.pbkdf2_hmac("sha256", propre.encode(), SEL.encode(), 600000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage: python3 repondre.py YOUR_ANSWER   example : 150")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Right answer. The flag:", texte.decode())
else:
    print("That is not the right answer.")
    sys.exit(1)
