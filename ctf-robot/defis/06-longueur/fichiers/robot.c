#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 21, 16, 7, 100, 16, 11, 110, 101, 17, 8, 22, 104, 110, 21, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { MESSAGE = 16, MODE = 24, MEMOIRE = 256 };

int main(int nombre, char **mots)
{
	char memoire[MEMOIRE] = {0};

	if (nombre != 3) {
		puts("Usage : ./robot LONGUEUR MESSAGE");
		return 2;
	}
	int longueur = atoi(mots[1]);

	if (longueur > MESSAGE) {
		puts("Trop long.");
		return 1;
	}
	unsigned char copie = (unsigned char)longueur;

	for (size_t i = 0; i < copie && mots[2][i] != '\0'; i++)
		memoire[i] = mots[2][i];
	printf("Message reçu, %d signes. Mode : %d\n", copie, memoire[MODE]);
	if (memoire[MODE] != 'R')
		return 1;
	ouvrir();
	return 0;
}
