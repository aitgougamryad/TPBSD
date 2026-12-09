"""Interface en ligne de commande : python cryptobox.py --help"""

import argparse
import sys

from vigenere import chiffrer, dechiffrer
from classiques import (cesar_chiffrer, cesar_dechiffrer, cesar_force_brute,
                        substitution_chiffrer, substitution_dechiffrer,
                        transposition_chiffrer, transposition_dechiffrer)
import brique3
from casseur import trouver_cle, essayer_longueurs, meilleure_longueur


def lire(args):
    if args.fichier:
        with open(args.fichier, encoding="utf-8") as f:
            return f.read()
    return args.texte


def main():
    if len(sys.argv) > 1 and sys.argv[1] in brique3.COMMANDES:
        return brique3.main(sys.argv[1:])
    parser = argparse.ArgumentParser(description="CryptoBox")
    sous = parser.add_subparsers(dest="commande", required=True)
    classiques = {
        "cesar-chiffrer": cesar_chiffrer,
        "cesar-dechiffrer": cesar_dechiffrer,
        "substitution-chiffrer": substitution_chiffrer,
        "substitution-dechiffrer": substitution_dechiffrer,
        "transposition-chiffrer": transposition_chiffrer,
        "transposition-dechiffrer": transposition_dechiffrer,
    }
    for nom in ("chiffrer", "dechiffrer", "casser", "bonus",
                "cesar-force", *classiques):
        p = sous.add_parser(nom)
        source = p.add_mutually_exclusive_group(required=True)
        source.add_argument("-t", "--texte")
        source.add_argument("-f", "--fichier")
        if nom in ("chiffrer", "dechiffrer"):
            p.add_argument("-k", "--cle", required=True)
        if nom in classiques:
            type_cle = int if nom.startswith("cesar") else str
            p.add_argument("-k", "--cle", type=type_cle, required=True)
        if nom == "casser":
            p.add_argument("-L", "--longueur", type=int, required=True)
    args = parser.parse_args()
    texte = lire(args)

    if args.commande in classiques:
        try:
            print(classiques[args.commande](texte, args.cle))
        except ValueError as erreur:
            sys.exit(f"Erreur : {erreur}")
    elif args.commande == "cesar-force":
        for k, clair in cesar_force_brute(texte):
            print(f"k={k:<2} {clair}")
    elif args.commande == "chiffrer":
        print(chiffrer(texte, args.cle))
    elif args.commande == "dechiffrer":
        print(dechiffrer(texte, args.cle))
    elif args.commande == "casser":
        cle = trouver_cle(texte, args.longueur)
        print("Clé trouvée :", cle)
        print(dechiffrer(texte, cle))
    else:
        essais = essayer_longueurs(texte)
        for longueur, cle, score, clair in essais:
            apercu = " ".join(clair.split())[:60]
            print(f"L={longueur:<2} clé={cle:<10} score={score:.2f}  {apercu}")
        choix = meilleure_longueur(essais)
        if choix is None:
            sys.exit("Aucune longueur ne donne un texte lisible.")
        print(f"\nLongueur retenue : {choix[0]}, clé : {choix[1]}\n")
        print(choix[3])


if __name__ == "__main__":
    main()
