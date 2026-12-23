import time

SIGNES = "abcdefghijkmnopqrstuvwxyzABCDEFGHJKLMNPQRSTUVWXYZ23456789"


def mot_de_passe(seconde):
    x = seconde % 2147483648
    mot = ""
    for _ in range(16):
        x = (x * 1103515245 + 12345) % 2147483648
        mot += SIGNES[(x >> 16) % len(SIGNES)]
    return mot


if __name__ == "__main__":
    print(mot_de_passe(int(time.time())))
