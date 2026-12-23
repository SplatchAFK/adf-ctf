#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const unsigned char contenu[] = {59, 49, 60, 58, 2, 57, 56, 46, 2, 59, 50, 40, 46, 38, 31, 23, 22, 17, 4, 8, 111, 23, 11, 111, 16, 4, 105, 5, 32};

static void ouvrir(void)
{
	for (size_t i = 0; i < sizeof contenu; i++)
		putchar(contenu[i] ^ 93);
	putchar('\n');
}

enum { FICHES = 4, TAILLE = 16 };

static char fiches[FICHES][TAILLE];
static int prises[FICHES];

static char *prendre(void)
{
	for (int i = 0; i < FICHES; i++)
		if (!prises[i]) {
			prises[i] = 1;
			return fiches[i];
		}
	return NULL;
}

static void rendre(const char *fiche)
{
	for (int i = 0; i < FICHES; i++)
		if (fiches[i] == fiche)
			prises[i] = 0;
}

int main(int nombre, char **mots)
{
	char *visiteur = NULL;

	if (nombre < 2)
		puts("Usage : ./robot [visiteur] [jeter] [note:TEXTE] [montrer], dans l'ordre que tu veux");
	for (int i = 1; i < nombre; i++) {
		if (strcmp(mots[i], "visiteur") == 0 && !visiteur) {
			visiteur = prendre();
			if (visiteur)
				strcpy(visiteur, "V");
		} else if (strcmp(mots[i], "jeter") == 0 && visiteur) {
			rendre(visiteur);
		} else if (strncmp(mots[i], "note:", 5) == 0) {
			char *note = prendre();

			if (note)
				snprintf(note, TAILLE, "%s", mots[i] + 5);
		} else if (strcmp(mots[i], "montrer") == 0 && visiteur) {
			printf("Rang du visiteur : %c\n", visiteur[0]);
			if (visiteur[0] == 'G')
				ouvrir();
		}
	}
	return 0;
}
