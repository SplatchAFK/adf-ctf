#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Ouvert ! Refais-le devant le vrai robot : adf gardien";

static void ouvrir(void)
{
	puts(contenu);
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
