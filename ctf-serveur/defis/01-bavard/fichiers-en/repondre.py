import hashlib
import sys

SEL = "4c0be374fc6920c7"
BOITE = bytes.fromhex("b58225703bb2a2cbecf3c05c14e5b18be46b942e170fb4f4b9ad34cdbf")


def ouvrir(reponse):
    propre = " ".join(reponse.lower().split()).rstrip(" .")
    masque = hashlib.pbkdf2_hmac("sha256", propre.encode(), SEL.encode(), 600000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage: python3 repondre.py YOUR_ANSWER   example : 198.51.100.4")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Right answer. The flag:", texte.decode())
else:
    print("That is not the right answer.")
    sys.exit(1)
