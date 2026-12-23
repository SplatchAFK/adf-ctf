import hashlib
import sys

SEL = "dbc953ea56b1084f"
BOITE = bytes.fromhex("572eb4f48e5a98ad4a6d4fa0ba66a033981d38443a88345e5b80a8b52b")


def ouvrir(reponse):
    masque = hashlib.pbkdf2_hmac("sha256", reponse.strip().lower().encode(), SEL.encode(), 150000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage : python3 repondre.py TA_REPONSE   exemple : /usr/bin/ls")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Bonne réponse. Le drapeau :", texte.decode())
else:
    print("Ce n'est pas la bonne réponse.")
    sys.exit(1)
