"""Casseur de Vigenere par analyse de fréquences."""

from vigenere import ALPHABET, normaliser, dechiffrer

# Mots courants du français, utilisés pour estimer la lisibilité (bonus)
MOTS_COURANTS = {
    "LE", "LA", "LES", "DE", "DES", "DU", "UN", "UNE", "ET", "EST", "EN",
    "QUE", "QUI", "DANS", "POUR", "PAS", "SUR", "AU", "AUX", "CE", "IL",
    "ELLE", "NE", "SE", "PLUS", "PAR", "AVEC", "SON", "SA", "SES",
}


def garder_lettres(texte):
    return "".join(c for c in normaliser(texte) if c in ALPHABET)


def decouper_colonnes(lettres, longueur):
    return [lettres[i::longueur] for i in range(longueur)]


def lettre_la_plus_frequente(colonne):
    compte = {}
    for c in colonne:
        compte[c] = compte.get(c, 0) + 1
    return max(compte, key=compte.get)


def trouver_cle(texte_chiffre, longueur):
    lettres = garder_lettres(texte_chiffre)
    if longueur < 1 or len(lettres) < longueur:
        raise ValueError("Longueur de clé invalide pour ce texte.")
    cle = ""
    for colonne in decouper_colonnes(lettres, longueur):
        e_chiffre = lettre_la_plus_frequente(colonne)
        decalage = (ALPHABET.index(e_chiffre) - ALPHABET.index("E")) % 26
        cle += ALPHABET[decalage]
    return cle


def score_lisibilite(texte):
    """Proportion de mots du texte qui sont des mots français courants."""
    mots = "".join(c if c in ALPHABET else " " for c in texte).split()
    if not mots:
        return 0.0
    return sum(m in MOTS_COURANTS for m in mots) / len(mots)


def essayer_longueurs(texte_chiffre, mini=2, maxi=10):
    """Retourne une liste (longueur, clé, score, texte clair)."""
    essais = []
    for longueur in range(mini, maxi + 1):
        cle = trouver_cle(texte_chiffre, longueur)
        clair = dechiffrer(texte_chiffre, cle)
        essais.append((longueur, cle, score_lisibilite(clair), clair))
    return essais


def meilleure_longueur(essais, seuil=0.20):
    """La plus petite longueur donnant un texte lisible, sinon None."""
    for essai in essais:
        if essai[2] >= seuil:
            return essai
    return None
