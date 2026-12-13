#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()

    if line.startswith("id,"):
        continue

    fields = line.split(",")

    if len(fields) != 6:
        continue

    categorie = fields[2]
    quantite = int(fields[3])
    prix = float(fields[4])

    chiffre_affaires = quantite * prix

    print(f"{categorie}\t{chiffre_affaires}")
