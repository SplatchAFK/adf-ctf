#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char contenu[] = "Ouvert ! Refais-le devant le vrai robot : adf gardien";

static void ouvrir(void)
{
	puts(contenu);
}

enum { NOM = 8, ACTION = NOM, MEMOIRE = 12 };

static void saluer(void)
{
	puts("Bonjour, visiteur.");
}

static void dormir(void)
{
	puts("Zzz");
}

int main(int nombre, char **mots)
{
	void (*const actions[])(void) = {saluer, dormir, ouvrir};
	char memoire[MEMOIRE] = {0};

	if (nombre < 2) {
		puts("Usage : ./robot TON_NOM [dormir]");
		return 2;
	}
	memoire[ACTION] = nombre > 2 && strcmp(mots[2], "dormir") == 0 ? '1' : '0';
	for (size_t i = 0; mots[1][i] != '\0' && i < MEMOIRE; i++)
		memoire[i] = mots[1][i];

	int action = memoire[ACTION] - '0';

	if (action < 0 || action > 2) {
		puts("Action inconnue.");
		return 1;
	}
	actions[action]();
	return 0;
}
