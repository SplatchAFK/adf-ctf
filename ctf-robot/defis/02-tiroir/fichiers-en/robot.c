#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 106, 11, 101, 17, 31, 5, 21, 21, 11, 7, 15, 30, 111, 17, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { MODE = 4, TIROIRS = 5, MEMOIRE = 13 };

int main(int nombre, char **mots)
{
	int memoire[MEMOIRE] = {0};
	int *tiroirs = memoire + TIROIRS;

	if (nombre != 3) {
		puts("Usage: ./robot DRAWER VALUE");
		return 2;
	}
	int tiroir = atoi(mots[1]);

	if (tiroir > 7 || tiroir < -TIROIRS) {
		puts("This drawer does not exist.");
		return 1;
	}
	tiroirs[tiroir] = atoi(mots[2]);
	printf("Stored. Mode: %d\n", memoire[MODE]);
	if (memoire[MODE] != 9)
		return 1;
	ouvrir();
	return 0;
}
