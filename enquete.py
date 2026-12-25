"""Semaine 4 : retrouver le coupable par comparaison d'empreintes (OpenCV).

Lancer : python enquete.py
"""

import os
import re
import sys

import cv2

from vigenere import dechiffrer

SEUIL = 0.60


def score(trace, empreinte):
    """Fonction de score de l'énoncé, recopiée à l'identique."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        meilleur = max(meilleur, res.max())
    return meilleur


def position_trace(trace, empreinte):
    """Même calcul que score(), mais retourne aussi l'angle et l'endroit
    de la meilleure correspondance : (score, angle, x, y, largeur, hauteur)
    en pixels de l'empreinte d'origine (pour annoter l'image)."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = (-1, 0, 0, 0, 0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h//4:3*h//4, w//4:3*w//4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, valeur, _, (x, y) = cv2.minMaxLoc(res)
        if valeur > meilleur[0]:
            ch, cw = centre.shape
            meilleur = (valeur, angle, x * 2, y * 2, cw * 2, ch * 2)
    return meilleur


def charger(chemin):
    image = cv2.imread(chemin, 0)  # niveaux de gris
    if image is None:
        sys.exit(f"Impossible de lire l'image : {chemin}")
    return image


def lire_suspects(dossier):
    """Retourne une liste (nom de team, clé, chemin). Fichier : Team27_COTON.png"""
    suspects = []
    for nom in sorted(os.listdir(dossier)):
        base, extension = os.path.splitext(nom)
        if extension.lower() not in (".png", ".jpg", ".jpeg", ".bmp"):
            continue
        if "_" not in base:
            print(f"Ignoré (nom sans clé, attendu Team_CLE) : {nom}")
            continue
        team, cle = base.rsplit("_", 1)
        suspects.append((team, cle.upper(), os.path.join(dossier, nom)))
    return suspects


def annoter(chemin, detail, sortie):
    """Entoure l'endroit de l'empreinte où la trace a été prise."""
    valeur, angle, x, y, w, h = detail
    image = cv2.cvtColor(charger(chemin), cv2.COLOR_GRAY2BGR)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 255), 3)
    texte = f"Trace prise ici (score {valeur:.2f})"
    (largeur_texte, _), _ = cv2.getTextSize(texte, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
    tx = min(x, image.shape[1] - largeur_texte - 5)
    cv2.putText(image, texte, (max(tx, 5), max(y - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    cv2.imwrite(sortie, image)


def extraire_code(clair):
    """Le code est le dernier mot après « LE CODE EST »."""
    m = re.search(r"LE CODE EST\s+([A-Z0-9]+)", clair)
    return m.group(1) if m else None


def main():
    trace = charger("trace.png")
    suspects = lire_suspects("suspects")
    if not suspects:
        sys.exit("Aucune empreinte dans le dossier suspects/.")

    resultats = []
    for team, cle, chemin in suspects:
        resultats.append((score(trace, charger(chemin)), team, cle, chemin))
    resultats.sort(reverse=True)

    print(f"{'Team':<12}{'Clé':<12}Score")
    for valeur, team, cle, _ in resultats:
        marque = "  <-- > seuil" if valeur > SEUIL else ""
        print(f"{team:<12}{cle:<12}{valeur:.3f}{marque}")
    print(f"Seuil utilisé : {SEUIL}\n")

    valeur, team, cle, chemin = resultats[0]
    if valeur <= SEUIL:
        print("Aucun score ne dépasse le seuil : réponse INCONNU")
        return

    print(f"Coupable : {team}, clé {cle}")
    if len(resultats) > 1:
        print(f"Deuxième score : {resultats[1][0]:.3f} ({resultats[1][1]})")
    annoter(chemin, position_trace(trace, charger(chemin)), "coupable_annote.png")
    print("Image annotée : coupable_annote.png")

    with open("message.txt", encoding="utf-8") as f:
        clair = dechiffrer(f.read(), cle)
    print("\n" + clair + "\n")
    print("Code :", extraire_code(clair) or "non trouvé (lisez la phrase)")


if __name__ == "__main__":
    main()
