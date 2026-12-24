import hashlib
import sys

SEL = "cd9689a9e4f247f2"
BOITE = bytes.fromhex("bbbb151c32e692b09cc0c54c6ed0beb57764d4ead230191dd8398a2792")


def ouvrir(reponse):
    propre = " ".join(reponse.lower().split()).rstrip(" .")
    masque = hashlib.pbkdf2_hmac("sha256", propre.encode(), SEL.encode(), 600000, 32)
    return bytes(a ^ b for a, b in zip(BOITE, masque))


if len(sys.argv) < 2:
    print("Usage: python3 repondre.py YOUR_ANSWER   example : Tao Urvelin")
    sys.exit(2)
texte = ouvrir(" ".join(sys.argv[1:]))
if texte.startswith(b"flag_des_fous"):
    print("Right answer. The flag:", texte.decode())
else:
    print("That is not the right answer.")
    sys.exit(1)
