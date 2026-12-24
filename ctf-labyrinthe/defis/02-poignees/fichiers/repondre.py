import hashlib
import sys

SEL = "077a64e23993e52b"
BOITE = bytes.fromhex("aee4b7d6bf07bb69083c357ad3bb8db936775c5ca64983b7bc04416e35")


def ouvrir(reponse):
    propre = " ".join(reponse.lower().split()).rstrip(" .")
    masque = hashlib.pbkdf2_hmac("sha256", propre.encode(), SEL.encode(), 600000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage : python3 repondre.py TA_REPONSE   exemple : 123456")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Bonne réponse. Le drapeau :", texte.decode())
else:
    print("Ce n'est pas la bonne réponse.")
    sys.exit(1)
