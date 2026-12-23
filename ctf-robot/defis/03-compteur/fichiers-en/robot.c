#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 100, 107, 22, 5, 8, 5, 14, 22, 10, 16, 27, 7, 13, 28, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

#include <stdint.h>

int main(int nombre, char **mots)
{
	if (nombre != 2) {
		puts("Usage: ./robot QUANTITY");
		return 2;
	}
	unsigned long quantite = strtoul(mots[1], NULL, 10);

	if (quantite == 0 || quantite > 60000) {
		puts("Quantity between 1 and 60000.");
		return 1;
	}
	uint16_t prix = (uint16_t)(quantite * 700);

	printf("%lu parts, %d tokens. You have 100.\n", quantite, prix);
	if (prix > 100)
		return 1;
	ouvrir();
	return 0;
}
