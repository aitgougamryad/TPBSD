"""Partie B : empreintes SHA-256 avec hashlib."""

import hashlib
import itertools
import string


def sha256_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_fichier(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """True si les deux fichiers ont la même empreinte."""
    return sha256_fichier(chemin1) == sha256_fichier(chemin2)


def retrouver_mot_de_passe(empreinte, longueur=4):
    """Essaie AAAA, AAAB... ZZZZ et garde celui qui a la même empreinte."""
    empreinte = empreinte.strip().lower()
    for lettres in itertools.product(string.ascii_uppercase, repeat=longueur):
        mot = "".join(lettres)
        if sha256_texte(mot) == empreinte:
            return mot
    return None
