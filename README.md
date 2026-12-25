# CryptoBox

## Lancement

Python 3 suffit, aucune installation n'est nécessaire (seulement `argparse` et `sys`, pour l'interface).


## Brique 1 (TP1)

Ces commandes ne gardent que les lettres A à Z (accents retirés).

```bash
python cryptobox.py cesar-chiffrer -t BONJOUR -k 3
python cryptobox.py cesar-force -t ERQMRXU
python cryptobox.py substitution-chiffrer -t ATTAQUE -k QWERTYUIOPASDFGHJKLZXCVBNM
python cryptobox.py transposition-chiffrer -t RENDEZVOUSAMIDI -k PORTE
python challenge1.py
```

Chaque commande `-chiffrer` a son équivalent `-dechiffrer`.

- **César** : `C = (M + k) mod 26`. La force brute affiche les résultats pour k = 1 à 25 ; l'utilisateur repère le texte lisible.
- **Substitution** : la lettre de rang i est remplacée par la lettre de rang i de la clé. La clé doit contenir les 26 lettres une seule fois. Le déchiffrement fait la recherche inverse.
- **Transposition** : le message, complété par des X, est découpé en colonnes lues dans l'ordre alphabétique du mot-clé (de gauche à droite en cas de lettre répétée). Le déchiffrement remet chaque bloc dans sa colonne, puis lit ligne par ligne. Les X de remplissage sont conservés.
- **Challenge** (`challenge1.py`) : pour chaque k, on retire César, puis la transposition, puis la substitution.

## Organisation

| Fichier | Rôle |
|---|---|
| `classiques.py` | César, substitution, transposition |
| `challenge1.py` | Résolution du challenge du TP1 |
| `vigenere.py` | Partie A : normalisation, chiffrement, déchiffrement |
| `casseur.py` | Partie B : analyse de fréquences et essai des longueurs |
| `cryptobox.py` | Interface en ligne de commande |
| `rsa.py` | TP3 partie A : RSA jouet codé à la main |
| `empreintes.py` | TP3 partie B : empreintes SHA-256 |
| `brique3.py` | Commandes RSA et SHA-256 de `cryptobox.py` |
| `challenge3.py` | Résolution du challenge du TP3 |
| `enquete.py` | TP4 : comparaison des empreintes, déchiffrement du message |

## Partie A : Vigenère

1. `normaliser` met le texte en majuscules, puis retire les accents avec une table écrite à la main.
2. `preparer_cle` convertit la clé en décalages (A = 0, ..., Z = 25). Une clé sans lettre est refusée.
3. Pour chaque lettre : `C = (P + K) mod 26` au chiffrement, `P = (C - K) mod 26` au déchiffrement. Les deux opérations partagent la même fonction, seul le signe change.
4. L'indice `i` de la clé n'avance que sur les lettres. Les espaces, chiffres et signes de ponctuation sont recopiés.



## Partie B : casseur

Avec une clé de longueur L, les lettres de rang 1, 1+L, 1+2L, etc. sont toutes décalées de la même valeur. Chaque colonne est donc un chiffrement de César.

1. `garder_lettres` conserve  les lettres.
2. `decouper_colonnes` forme les L colonnes avec `lettres[i::L]`.
3. `lettre_la_plus_frequente` compte les lettres avec un dictionnaire. La plus fréquente est supposée être un E chiffré.
4. `décalage = (lettre - E) mod 26` donne la lettre de clé.
5. Les L lettres sont assemblées, puis le texte est déchiffré pour vérification.

### Longueur inconnue

La commande `bonus` essaie L = 2 à 10. Pour chaque essai, `score_lisibilite` calcule la proportion de mots qui figurent dans une petite liste de mots français courants (LE, DE, ET, QUE...). Le programme retient la **plus petite** longueur dont le score atteint 0,20 qui est un seuil empirique. La plus petite longueur est préférée car un multiple de la bonne longueur peut aussi donner un texte lisible, avec la clé répétée. L'aperçu de chaque essai permet de vérifier le choix à l'œil.


## Limites

- La méthode suppose que E est la lettre la plus fréquente de chaque colonne. C'est généralement vrai pour un long texte français, mais pas garanti pour un texte court, une longue clé ou un texte écrit sans la lettre E.
- En cas d'égalité entre deux lettres, la première rencontrée dans la colonne est choisie.
- Amélioration possible : comparer les 26 décalages de chaque colonne à toutes les fréquences du français.
- La table d'accents couvre les caractères du français, pas ceux de toutes les langues.

## Captures d'écran
1/
>python cryptobox.py chiffrer -t "ATTAQUE A L'AUBE" -k CLE
CEXCBYG L P'CFFG

>python cryptobox.py chiffrer -t "LA CLE, 14H" -k TP
EP VAX, 14W

POUR CASSEUR ET BONUS VOIR CAPTURES/

## Brique 3 (TP3) : RSA jouet et SHA-256

```bash
# Calcul de n, phi et d
python cryptobox.py rsa-cles -p 5 -q 11 -e 3
# Chiffrer le nombre 9
python cryptobox.py rsa-chiffrer -t 9 -e 3 -n 55 --nombre
# Chiffrer le mot BSD, lettre par lettre
python cryptobox.py rsa-chiffrer -t BSD -e 3 -n 55
# Déchiffrer la suite de nombres
python cryptobox.py rsa-dechiffrer -c 1 2 27 -d 27 -n 55
# Casse RSA avec la clé publique seule
python cryptobox.py rsa-casser -n 8201 -e 13 -c 967 967 1715 6561 7274 2690 655 967
# Empreinte SHA-256 d'un texte
python cryptobox.py sha-texte -t abc
# Empreinte SHA-256 d'un fichier
python cryptobox.py sha-fichier -f flag.txt
# Deux fichiers : identiques ou différents ?
python cryptobox.py sha-comparer flag.txt bonus.txt
# Retrouver le mot de passe de 4 lettres à partir de son empreinte
python cryptobox.py sha-bruteforce -s 4d6840a0f457240e5b6782b40989129bac5081ea186dba4bec0c05bd755f3d3e
# Les trois réponses du challenge
python challenge3.py
```

### RSA (`rsa.py`)
- `puissance_mod(m, e, n)` : `r = 1`, puis `e` fois `r = (r * m) mod n`. Aucune fonction `pow` n'est utilisée.
- `fabriquer_cles(p, q, e)` : calcule `n = p*q` et `phi = (p-1)(q-1)`, vérifie `n > 25` et qu'aucun nombre de 2 à `e` ne divise à la fois `e` et `phi`, puis cherche `d` en essayant 1, 2, 3... jusqu'à `(e*d) mod phi = 1`.
- Chiffrer : `c = m^e mod n`. Déchiffrer : `m = c^d mod n`. Chaque lettre est chiffrée seule (A = 0 ... Z = 25).
- `casser_rsa(n, e, nombres)` : essaie les diviseurs 2, 3, 4... pour trouver `p` et `q`, puis calcule `phi`, `d` et déchiffre. Cela marche car `n` est petit ; avec un vrai RSA, factoriser `n` est trop couteux.

### SHA-256 (`empreintes.py`)
Avec `hashlib` : empreinte d'un texte, d'un fichier (lu par blocs), comparaison de deux fichiers (mêmes empreintes = identiques), et recherche d'un mot de passe de 4 lettres en essayant AAAA à ZZZZ (456 976 essais) jusqu'à trouver la même empreinte.

### Exemples du sujet vérifiés
`n = 55, phi = 40, d = 27` ; chiffrer 9 donne 14 ; BSD donne `1 2 27` ; `n = 3233, d = 2753` ; 65 donne 2790 ; empreintes de `abc`, du texte vide et de `BSD`.

### Captures d'écran du TP3
### Challenge:
![Challenge du TP3](CAPTURES/Challenge3.png)


### Réponses du TP3:
![Réponses du TP3](CAPTURES/Reponse%20tp3.png)


## TP4 : L'interro a fuité

### Lancement
Le dossier doit contenir :

```text
trace.png                  la trace relevée sur la clé USB
suspects/Team_FUSAIN.png   une empreinte par fichier, nommée Team_CLE
message.txt                le message chiffré avec Vigenère
```

```bash
python enquete.py
```

Le programme affiche le tableau des scores, désigne le coupable, déchiffre le message et affiche le code. Il enregistre aussi `coupable_annote.png`.

### Fonctionnement
1. `score(trace, empreinte)` est la fonction de l'énoncé. La trace et l'empreinte sont réduites de moitié. La trace est tournée de -60 à +60 degrés (pas de 3), et on garde son centre pour écarter le fond gris. `cv2.matchTemplate` fait glisser ce centre sur toute l'empreinte et mesure la ressemblance à chaque position. Le meilleur score sur tous les angles est retenu.
2. `enquete.py` compare la trace à chaque empreinte du dossier `suspects/` et trie les scores.
3. Si le meilleur score dépasse le **seuil de 0,60**, c'est le coupable. Sa clé déchiffre le message avec `vigenere.py`, et le code est le mot qui suit « LE CODE EST ». Sinon, la réponse est `INCONNU`.
4. `position_trace` refait le même calcul, mais retourne aussi la position de la meilleure correspondance (avec `cv2.minMaxLoc`). Elle sert à annoter l'empreinte du coupable.

### Résultat
Le coupable est l'empreinte de clé **FUSAIN**, avec un score de **0,707**, au-dessus du seuil de 0,60. Le message déchiffré avec la clé FUSAIN est : « TOUT A ETE CHIFFRE, SAUF MA BONNE HUMEUR. LE VRAI SUJET RESTE SECRET. LE CODE EST MAKROUD. » Le code est **MAKROUD**.

### Affichage de l'exécution :
![Résultat de l'exécution, scores](CAPTURES/Resultat_exec.png)
![Résultat de l'exécution, coupable et code](CAPTURES/Resultat_exec2.png)

### Tableau des scores
Empreintes comparées : 49 (les 5 de mon carnet et celles récupérées auprès des autres teams ; les doublons de fichiers ont été retirés). Seuil utilisé : **0,60**.

| Rang | Clé de l'empreinte | Score |
|---|---|---|
| 1 | FUSAIN | 0.707 |
| 2 | ORCHIDEE | 0.378 |
| 3 | MENTHE | 0.323 |
| 4 | ACACIA | 0.304 |
| 5 | SAPIN | 0.300 |
| 6 | FIGUIER | 0.296 |
| 7 | NOISETTE | 0.292 |
| 8 | ERABLE | 0.278 |
| 9 | BASILIC | 0.278 |
| 10 | ANIS | 0.276 |
| 11 | JASMIN | 0.276 |
| 12 | MUSCADE | 0.275 |
| 13 | COTON | 0.275 |
| 14 | CERISIER | 0.274 |
| 15 | SAFRAN | 0.269 |
| 16 | PECHER | 0.268 |
| 17 | OLIVIER | 0.266 |
| 18 | CHENE | 0.265 |
| 19 | EBENE | 0.264 |
| 20 | PLATANE | 0.263 |
| 21 | TAMARIN | 0.262 |
| 22 | CANNELLE | 0.262 |
| 23 | SEQUOIA | 0.259 |
| 24 | TULIPE | 0.258 |
| 25 | POIVRIER | 0.258 |
| 26 | NOYER | 0.257 |
| 27 | PIMENT | 0.250 |
| 28 | HETRE | 0.250 |
| 29 | MYRTILLE | 0.250 |
| 30 | VANILLE | 0.242 |
| 31 | ORANGER | 0.240 |
| 32 | CUMIN | 0.235 |
| 33 | AMANDE | 0.234 |
| 34 | FRAMBOISE | 0.224 |
| 35 | MELEZE | 0.222 |
| 36 | LAVANDE | 0.221 |
| 37 | PIVOINE | 0.221 |
| 38 | ROMARIN | 0.218 |
| 39 | GINGEMBRE | 0.216 |
| 40 | CORIANDRE | 0.206 |
| 41 | GLYCINE | 0.202 |
| 42 | MIMOSA | 0.202 |
| 43 | PEUPLIER | 0.201 |
| 44 | CITRON | 0.201 |
| 45 | TILLEUL | 0.200 |
| 46 | BAMBOU | 0.198 |
| 47 | BOULEAU | 0.197 |
| 48 | CYPRES | 0.197 |
| 49 | LILAS | 0.194 |

### Le piège rencontré :
L'empreinte de clé **ORCHIDEE** (qui était dans notre carnet) ressemble beaucoup à celle de FUSAIN : même forme de boucle, même cicatrice blanche en bas à gauche (voir l'image ci-dessous). À l'œil, on pourrait les confondre. Pourtant son score n'est que de **0,378**, bien en dessous du seuil de 0,60, contre 0,707 pour FUSAIN. C'est le faux jumeau : un score nettement plus bas montre que la trace ne correspond pas à elle. Il ne faut donc pas décider à l'œil, mais appliquer le seuil.

![FUSAIN (gauche) et ORCHIDEE (droite)](CAPTURES/comparaison_FUSAIN_ORCHIDEE.png)

Le piège du « faux doigt » (une trace qui n'appartient à personne, réponse `INCONNU`) ne s'applique pas ici : un score dépasse le seuil.

### Empreinte du coupable annotée (bonus)
Le cadre rouge entoure l'endroit de l'empreinte de FUSAIN où la trace a été prise.

![Empreinte de FUSAIN annotée](CAPTURES/COUPABLE_FUSAIN_annote.png)

### Limite
- Un score proche du seuil reste difficile à interpréter.



