#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "la copie est ouverte, va voir adf gardien";

static void ouvrir(void)
{
	puts(contenu);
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
		memoire[MESSAGE + i] = contenu[i];
	for (size_t i = 0; mots[1][i] != '\0' && i < MESSAGE; i++)
		memoire[i] = mots[1][i];
	printf("Tu as dit : %s\n", memoire);
	if (strcmp(mots[1], memoire + MESSAGE) == 0)
		ouvrir();
	return 0;
}
