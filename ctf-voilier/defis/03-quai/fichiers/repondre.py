import hashlib
import sys

SEL = "3e6ca841769b00d1"
BOITE = bytes.fromhex("fe923836e6ee0b7db8988265651297160c928272ee1fb3208f8100b1ae")


def ouvrir(reponse):
    masque = hashlib.pbkdf2_hmac("sha256", reponse.strip().lower().encode(), SEL.encode(), 150000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage : python3 repondre.py TA_REPONSE   exemple : Havre-Grisel")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Bonne réponse. Le drapeau :", texte.decode())
else:
    print("Ce n'est pas la bonne réponse.")
    sys.exit(1)
