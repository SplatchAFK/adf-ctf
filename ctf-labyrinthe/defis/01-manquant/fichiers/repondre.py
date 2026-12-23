import hashlib
import sys

SEL = "b2c086154c0e3c27"
BOITE = bytes.fromhex("e5fa4c31f10b2652a81c2254233053bd54156e44991ff6ee830144fafd")


def ouvrir(reponse):
    masque = hashlib.pbkdf2_hmac("sha256", reponse.strip().lower().encode(), SEL.encode(), 150000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage : python3 repondre.py TA_REPONSE   exemple : 42")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Bonne réponse. Le drapeau :", texte.decode())
else:
    print("Ce n'est pas la bonne réponse.")
    sys.exit(1)
