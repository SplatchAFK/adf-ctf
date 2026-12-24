#include <stdio.h>

enum { NOM = 8, ACCES = 8, FICHE = 12 };

static const char contenu[] = "Ouvert ! Refais la même chose devant le gardien : adf gardien";

int main(int nombre, char **mots)
{
	char fiche[FICHE] = {0};

	if (nombre != 2) {
		puts("Usage : ./serrure NOM, 8 lettres au plus");
		return 2;
	}
	fiche[ACCES] = 'N';
	for (int i = 0; mots[1][i] != '\0' && i < FICHE; i++)
		fiche[i] = mots[1][i];
	printf("Bonjour %.*s. Acces : %c\n", NOM, fiche, fiche[ACCES]);
	if (fiche[ACCES] != 'O')
		return 1;
	puts(contenu);
	return 0;
}
