#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Ouvert ! Refais-le devant le vrai robot : adf gardien";

static void ouvrir(void)
{
	puts(contenu);
}

enum { MODE = 4, TIROIRS = 5, MEMOIRE = 13 };

int main(int nombre, char **mots)
{
	int memoire[MEMOIRE] = {0};
	int *tiroirs = memoire + TIROIRS;

	if (nombre != 3) {
		puts("Usage : ./robot TIROIR VALEUR");
		return 2;
	}
	int tiroir = atoi(mots[1]);

	if (tiroir > 7 || tiroir < -TIROIRS) {
		puts("Ce tiroir n'existe pas.");
		return 1;
	}
	tiroirs[tiroir] = atoi(mots[2]);
	printf("Rangé. Mode : %d\n", memoire[MODE]);
	if (memoire[MODE] != 9)
		return 1;
	ouvrir();
	return 0;
}
