#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 10, 27, 19, 101, 25, 13, 5, 106, 9, 22, 28, 14, 11, 14, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { NOM = 12, BATTERIE = NOM, MEMOIRE = 32 };

int main(int nombre, char **mots)
{
	unsigned char memoire[MEMOIRE] = {0};

	if (nombre != 2) {
		puts("Usage : ./robot TON_NOM");
		return 2;
	}
	for (size_t i = 0; mots[1][i] != '\0' && i < MEMOIRE; i++)
		memoire[i] = (unsigned char)mots[1][i];

	int batterie = memoire[BATTERIE] + memoire[BATTERIE + 1] * 256;

	printf("Bonjour. Batterie : %d\n", batterie);
	if (batterie != 20555)
		return 1;
	ouvrir();
	return 0;
}
