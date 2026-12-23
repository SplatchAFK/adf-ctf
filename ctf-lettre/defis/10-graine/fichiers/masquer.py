import sys


def masque(graine, taille):
    x = graine
    suite = []
    for _ in range(taille):
        x = (x * 75 + 74) % 65537
        suite.append(x >> 3 & 255)
    return suite


graine = int(sys.argv[1])
texte = sys.stdin.read().strip().encode()
print(bytes(a ^ b for a, b in zip(texte, masque(graine, len(texte)))).hex())
