"""Partie A : RSA jouet, sans bibliothèque RSA ni pow(m, e, n)."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def puissance_mod(m, e, n):
    """m^e mod n : r = 1, puis e fois r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def verifier_e(e, phi):
    """Aucun nombre de 2 à e ne doit diviser à la fois e et phi."""
    return all(not (e % i == 0 and phi % i == 0) for i in range(2, e + 1))


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'à (e * d) mod phi = 1."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Pas d'inverse de e modulo phi.")


def fabriquer_cles(p, q, e):
    """Retourne (n, phi, d)."""
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas premier avec phi.")
    return n, phi, trouver_d(e, phi)


def chiffrer_nombre(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer_nombre(c, d, n):
    return puissance_mod(c, d, n)


def chiffrer_mot(mot, e, n):
    """Chaque lettre est chiffrée seule (A = 0 ... Z = 25)."""
    return [puissance_mod(ALPHABET.index(c), e, n) for c in mot.upper() if c in ALPHABET]


def dechiffrer_mot(nombres, d, n):
    return "".join(ALPHABET[puissance_mod(c, d, n)] for c in nombres)


def factoriser(n):
    """Premier diviseur trouvé en essayant 2, 3, 4... Retourne (p, q)."""
    for p in range(2, n):
        if n % p == 0:
            return p, n // p
    raise ValueError("n est premier.")


def casser_rsa(n, e, nombres):
    """Retrouve p, q, phi, d à partir de (n, e), puis déchiffre."""
    p, q = factoriser(n)
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    return p, q, phi, d, dechiffrer_mot(nombres, d, n)
