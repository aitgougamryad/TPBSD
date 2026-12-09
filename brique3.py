"""Commandes de la séance 3 (RSA et SHA-256), appelées par cryptobox.py."""

import argparse
import sys

from rsa import (fabriquer_cles, chiffrer_nombre, dechiffrer_nombre,
                 chiffrer_mot, dechiffrer_mot, casser_rsa)
from empreintes import (sha256_texte, sha256_fichier, comparer_fichiers,
                        retrouver_mot_de_passe)

COMMANDES = {"rsa-cles", "rsa-chiffrer", "rsa-dechiffrer", "rsa-casser",
             "sha-texte", "sha-fichier", "sha-comparer", "sha-bruteforce"}


def main(argv):
    parser = argparse.ArgumentParser(prog="cryptobox.py")
    sous = parser.add_subparsers(dest="commande", required=True)

    p = sous.add_parser("rsa-cles")
    for nom in ("p", "q", "e"):
        p.add_argument(f"-{nom}", type=int, required=True)

    p = sous.add_parser("rsa-chiffrer")
    p.add_argument("-t", "--texte", required=True, help="un mot, ou un nombre avec --nombre")
    p.add_argument("-e", type=int, required=True)
    p.add_argument("-n", type=int, required=True)
    p.add_argument("--nombre", action="store_true", help="chiffrer un seul nombre")

    p = sous.add_parser("rsa-dechiffrer")
    p.add_argument("-c", "--chiffres", nargs="+", type=int, required=True)
    p.add_argument("-d", type=int, required=True)
    p.add_argument("-n", type=int, required=True)
    p.add_argument("--nombre", action="store_true", help="déchiffrer un seul nombre")

    p = sous.add_parser("rsa-casser")
    p.add_argument("-n", type=int, required=True)
    p.add_argument("-e", type=int, required=True)
    p.add_argument("-c", "--chiffres", nargs="+", type=int, required=True)

    p = sous.add_parser("sha-texte")
    p.add_argument("-t", "--texte", required=True)
    p = sous.add_parser("sha-fichier")
    p.add_argument("-f", "--fichier", required=True)
    p = sous.add_parser("sha-comparer")
    p.add_argument("fichier1")
    p.add_argument("fichier2")
    p = sous.add_parser("sha-bruteforce")
    p.add_argument("-s", "--empreinte", required=True)

    a = parser.parse_args(argv)
    try:
        if a.commande == "rsa-cles":
            n, phi, d = fabriquer_cles(a.p, a.q, a.e)
            print(f"n = {n}, phi = {phi}, d = {d}")
        elif a.commande == "rsa-chiffrer":
            if a.nombre:
                print(chiffrer_nombre(int(a.texte), a.e, a.n))
            else:
                print(*chiffrer_mot(a.texte, a.e, a.n))
        elif a.commande == "rsa-dechiffrer":
            if a.nombre:
                print(dechiffrer_nombre(a.chiffres[0], a.d, a.n))
            else:
                print(dechiffrer_mot(a.chiffres, a.d, a.n))
        elif a.commande == "rsa-casser":
            p_, q_, phi, d, mot = casser_rsa(a.n, a.e, a.chiffres)
            print(f"p = {p_}, q = {q_}, phi = {phi}, d = {d}")
            print("Message :", mot)
        elif a.commande == "sha-texte":
            print(sha256_texte(a.texte))
        elif a.commande == "sha-fichier":
            print(sha256_fichier(a.fichier))
        elif a.commande == "sha-comparer":
            if comparer_fichiers(a.fichier1, a.fichier2):
                print("Fichiers identiques.")
            else:
                print("Fichiers différents (modifiés).")
        else:
            mot = retrouver_mot_de_passe(a.empreinte)
            print("Mot de passe :", mot if mot else "introuvable")
    except (ValueError, OSError) as erreur:
        sys.exit(f"Erreur : {erreur}")
