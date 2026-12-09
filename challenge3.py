"""Challenge du TP3 (groupe 40)."""

from rsa import dechiffrer_mot, casser_rsa
from empreintes import retrouver_mot_de_passe

print("Flag RSA      :", dechiffrer_mot(
    [31194, 19379, 30510, 19009, 22785, 30360, 19009, 14755], 3107, 34547))

p, q, phi, d, mot = casser_rsa(8201, 13, [967, 967, 1715, 6561, 7274, 2690, 655, 967])
print(f"Flag casse RSA: {mot}  (p={p}, q={q}, phi={phi}, d={d})")

print("Bonus         :", retrouver_mot_de_passe(
    "4d6840a0f457240e5b6782b40989129bac5081ea186dba4bec0c05bd755f3d3e"))
