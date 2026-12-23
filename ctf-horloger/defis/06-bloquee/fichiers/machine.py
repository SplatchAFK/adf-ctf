import sys

NOMS = ["fin", "mettre", "copier", "ajouter", "retirer", "ou-seul", "lire", "ecrire", "comparer", "sauter", "si-egal", "si-different", "charger", "ranger"]
FORMES = {"fin": "", "mettre": "rn", "copier": "rr", "ajouter": "rr", "retirer": "rr", "ou-seul": "rr", "lire": "r", "ecrire": "r", "comparer": "rr", "sauter": "a", "si-egal": "a", "si-different": "a", "charger": "rr", "ranger": "rr"}


def decouper(memoire, place):
    nom = NOMS[memoire[place]] if memoire[place] < len(NOMS) else "?"
    return nom, memoire[place + 1:place + 1 + len(FORMES.get(nom, ""))]


def montrer(memoire):
    place = 0
    while place < len(memoire):
        nom, mots = decouper(memoire, place)
        if nom == "?":
            print(f"{place:3}  donnée {memoire[place]:3} {chr(memoire[place]) if 32 <= memoire[place] < 127 else ''}")
            place += 1
            continue
        print(f"{place:3}  {nom:13}" + ", ".join(f"r{m}" if f == "r" else str(m) for f, m in zip(FORMES[nom], mots)))
        place += 1 + len(mots)


def tourner(memoire, entree):
    memoire = bytearray(memoire) + bytearray(256 - len(memoire))
    r = [0] * 256
    place = egal = lus = tours = 0
    while tours < 100000:
        tours += 1
        nom, m = decouper(memoire, place)
        place += 1 + len(m)
        if nom == "fin":
            return
        if nom == "?":
            print("\nLa machine s'est cassée.")
            return
        if nom == "mettre":
            r[m[0]] = m[1]
        elif nom == "copier":
            r[m[0]] = r[m[1]]
        elif nom == "ajouter":
            r[m[0]] = (r[m[0]] + r[m[1]]) % 256
        elif nom == "retirer":
            r[m[0]] = (r[m[0]] - r[m[1]]) % 256
        elif nom == "ou-seul":
            r[m[0]] ^= r[m[1]]
        elif nom == "lire":
            r[m[0]] = entree[lus] if lus < len(entree) else 0
            lus += 1
        elif nom == "ecrire":
            print(chr(r[m[0]]), end="")
        elif nom == "comparer":
            egal = r[m[0]] == r[m[1]]
        elif nom == "sauter" or (nom == "si-egal" and egal) or (nom == "si-different" and not egal):
            place = m[0]
        elif nom == "charger":
            r[m[0]] = memoire[r[m[1]]]
        elif nom == "ranger":
            memoire[r[m[1]]] = r[m[0]]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage : python3 machine.py montre.bin MOT")
    if sys.argv[1] == "--lire":
        montrer(open(sys.argv[2], "rb").read())
    else:
        tourner(open(sys.argv[1], "rb").read(), " ".join(sys.argv[2:]).encode())
        print()
