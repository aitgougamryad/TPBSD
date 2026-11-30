"""Challenge du TP1 : César (couche 3), transposition (2), substitution (1)."""

from classiques import (cesar_force_brute, transposition_dechiffrer,
                        substitution_dechiffrer)

MESSAGE = "DRSRLWCTAK"
CLE_SUBSTITUTION = "GKYTCUREJBOIDPSWVZQLFAXHNM"
MOT_CLE = "PRUNE"

for k, etape in cesar_force_brute(MESSAGE):
    etape = transposition_dechiffrer(etape, MOT_CLE)
    print(f"k={k:<2} {substitution_dechiffrer(etape, CLE_SUBSTITUTION)}")
