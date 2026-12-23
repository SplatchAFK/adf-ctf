#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 107, 111, 11, 107, 28, 22, 25, 11, 12, 7, 14, 15, 19, 4, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { NOM = 10, VERROU = NOM, MEMOIRE = 16 };

int main(int nombre, char **mots)
{
	char memoire[MEMOIRE] = {0};
	size_t taille = 0;

	memoire[VERROU] = 1;
	if (nombre != 2) {
		puts("Usage : ./robot TON_NOM");
		return 2;
	}
	while (mots[1][taille] != '\0' && taille < NOM) {
		memoire[taille] = mots[1][taille];
		taille++;
	}
	memoire[taille] = '\0';
	printf("Bonjour %s. Verrou : %d\n", memoire, memoire[VERROU]);
	if (memoire[VERROU] != 0)
		return 1;
	ouvrir();
	return 0;
}
