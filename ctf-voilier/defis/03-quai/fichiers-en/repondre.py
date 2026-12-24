import hashlib
import sys

SEL = "3e6ca841769b00d1"
BOITE = bytes.fromhex("b4a5e5fb2a47c3fb6465f7f9c370c2da3d97d4b85097e250e58eda7901")


def ouvrir(reponse):
    propre = " ".join(reponse.lower().split()).rstrip(" .")
    masque = hashlib.pbkdf2_hmac("sha256", propre.encode(), SEL.encode(), 600000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage: python3 repondre.py YOUR_ANSWER   example : Havre-Grisel")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Right answer. The flag:", texte.decode())
else:
    print("That is not the right answer.")
    sys.exit(1)
