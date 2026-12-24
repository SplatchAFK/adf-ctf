#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Open! Do it again with the real robot: adf gardien";

static void ouvrir(void)
{
	puts(contenu);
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
