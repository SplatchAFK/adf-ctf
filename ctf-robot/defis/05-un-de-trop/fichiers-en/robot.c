#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Open! Do it again with the real robot: adf gardien";

static void ouvrir(void)
{
	puts(contenu);
}

enum { NOM = 10, VERROU = NOM, MEMOIRE = 16 };

int main(int nombre, char **mots)
{
	char memoire[MEMOIRE] = {0};
	size_t taille = 0;

	memoire[VERROU] = 1;
	if (nombre != 2) {
		puts("Usage: ./robot YOUR_NAME");
		return 2;
	}
	while (mots[1][taille] != '\0' && taille < NOM) {
		memoire[taille] = mots[1][taille];
		taille++;
	}
	memoire[taille] = '\0';
	printf("Hello %s. Bolt: %d\n", memoire, memoire[VERROU]);
	if (memoire[VERROU] != 0)
		return 1;
	ouvrir();
	return 0;
}
