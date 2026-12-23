import hashlib
import sys

SEL = "7b7a586beaa94358"
BOITE = bytes.fromhex("72ac811259be539a1ec26667c299826f98388176ec65f316dd3585e27f")


def ouvrir(reponse):
    masque = hashlib.pbkdf2_hmac("sha256", reponse.strip().lower().encode(), SEL.encode(), 150000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage : python3 repondre.py TA_REPONSE   exemple : braane")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Bonne réponse. Le drapeau :", texte.decode())
else:
    print("Ce n'est pas la bonne réponse.")
    sys.exit(1)
