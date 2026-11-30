"""Chiffrement et déchiffrement de Vigenère, sans bibliothèque."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Table écrite à la main pour retirer les accents (après passage en majuscules)
ACCENTS = {
    "À": "A", "Â": "A", "Ä": "A", "Ç": "C",
    "É": "E", "È": "E", "Ê": "E", "Ë": "E",
    "Î": "I", "Ï": "I", "Ô": "O", "Ö": "O",
    "Ù": "U", "Û": "U", "Ü": "U", "Ÿ": "Y",
    "Œ": "OE", "Æ": "AE",
}


def normaliser(texte):
    """Met en majuscules et retire les accents. Le reste est inchangé."""
    return "".join(ACCENTS.get(c, c) for c in texte.upper())


def preparer_cle(cle):
    """Transforme la clé en liste de décalages (A = 0, B = 1, ...)."""
    decalages = [ALPHABET.index(c) for c in normaliser(cle) if c in ALPHABET]
    if not decalages:
        raise ValueError("La clé doit contenir au moins une lettre.")
    return decalages


def _vigenere(texte, cle, sens):
    """sens = +1 pour chiffrer, -1 pour déchiffrer."""
    decalages = preparer_cle(cle)
    resultat = []
    i = 0  # position dans la clé : n'avance que sur les lettres
    for c in normaliser(texte):
        if c in ALPHABET:
            d = decalages[i % len(decalages)]
            resultat.append(ALPHABET[(ALPHABET.index(c) + sens * d) % 26])
            i += 1
        else:
            resultat.append(c)  # espace, chiffre, ponctuation : recopié
    return "".join(resultat)


def chiffrer(texte, cle):
    return _vigenere(texte, cle, +1)


def dechiffrer(texte, cle):
    return _vigenere(texte, cle, -1)
