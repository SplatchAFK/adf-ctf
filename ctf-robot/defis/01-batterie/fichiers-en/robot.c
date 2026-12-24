#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Open! Do it again with the real robot: adf gardien";

static void ouvrir(void)
{
	puts(contenu);
}

enum { NOM = 12, BATTERIE = NOM, MEMOIRE = 32 };

int main(int nombre, char **mots)
{
	unsigned char memoire[MEMOIRE] = {0};

	if (nombre != 2) {
		puts("Usage: ./robot YOUR_NAME");
		return 2;
	}
	for (size_t i = 0; mots[1][i] != '\0' && i < MEMOIRE; i++)
		memoire[i] = (unsigned char)mots[1][i];

	int batterie = memoire[BATTERIE] + memoire[BATTERIE + 1] * 256;

	printf("Hello. Battery: %d\n", batterie);
	if (batterie != 20555)
		return 1;
	ouvrir();
	return 0;
}
