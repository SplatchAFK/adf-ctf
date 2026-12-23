#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 15, 14, 31, 14, 25, 7, 14, 100, 110, 11, 28, 30, 13, 106, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { MESSAGE = 16, MEMOIRE = 64 };

int main(int nombre, char **mots)
{
	char memoire[MEMOIRE] = {0};

	if (nombre != 2) {
		puts("Usage : ./robot MESSAGE");
		return 2;
	}
	for (size_t i = 0; i < sizeof contenu; i++)
		memoire[MESSAGE + i] = (char)(contenu[i] ^ 93);
	for (size_t i = 0; mots[1][i] != '\0' && i < MESSAGE; i++)
		memoire[i] = mots[1][i];
	printf("Tu as dit : %s\n", memoire);
	if (strcmp(mots[1], memoire + MESSAGE) == 0)
		ouvrir();
	return 0;
}
