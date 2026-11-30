"""César, substitution et transposition par colonnes.

Convention : uniquement des lettres de A à Z, sans espaces ni accents.
"""

from vigenere import ALPHABET, normaliser


def nettoyer(texte):
    """Majuscules, accents retirés, seules les lettres A à Z sont gardées."""
    return "".join(c for c in normaliser(texte) if c in ALPHABET)


# --- César ---

def cesar_chiffrer(texte, k):
    """C = (M + k) mod 26"""
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in nettoyer(texte))


def cesar_dechiffrer(texte, k):
    return cesar_chiffrer(texte, -k)


def cesar_force_brute(texte):
    """Retourne la liste (k, texte déchiffré) pour k = 1 à 25."""
    return [(k, cesar_dechiffrer(texte, k)) for k in range(1, 26)]


# --- Substitution ---

def _verifier_alphabet(cle):
    cle = cle.upper()
    if len(cle) != 26 or set(cle) != set(ALPHABET):
        raise ValueError("La clé doit contenir les 26 lettres, une fois chacune.")
    return cle


def substitution_chiffrer(texte, cle):
    cle = _verifier_alphabet(cle)
    return "".join(cle[ALPHABET.index(c)] for c in nettoyer(texte))


def substitution_dechiffrer(texte, cle):
    cle = _verifier_alphabet(cle)
    return "".join(ALPHABET[cle.index(c)] for c in nettoyer(texte))


# --- Transposition par colonnes ---

def ordre_colonnes(mot_cle):
    """Indices des colonnes dans l'ordre de lecture.

    Ordre alphabétique des lettres du mot-clé. Si une lettre est répétée,
    la colonne la plus à gauche passe en premier.
    """
    mot_cle = nettoyer(mot_cle)
    if not mot_cle:
        raise ValueError("Le mot-clé doit contenir au moins une lettre.")
    return sorted(range(len(mot_cle)), key=lambda i: (mot_cle[i], i))


def transposition_chiffrer(texte, mot_cle):
    ordre = ordre_colonnes(mot_cle)
    n = len(ordre)
    texte = nettoyer(texte)
    texte += "X" * (-len(texte) % n)  # complète la dernière ligne
    return "".join(texte[i::n] for i in ordre)


def transposition_dechiffrer(texte, mot_cle):
    """Les X de remplissage sont conservés."""
    ordre = ordre_colonnes(mot_cle)
    n = len(ordre)
    texte = nettoyer(texte)
    if len(texte) % n:
        raise ValueError("La longueur doit être un multiple de celle du mot-clé.")
    lignes = len(texte) // n
    colonnes = [""] * n
    for rang, i in enumerate(ordre):
        colonnes[i] = texte[rang * lignes:(rang + 1) * lignes]
    return "".join(colonnes[i][l] for l in range(lignes) for i in range(n))
