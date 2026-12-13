#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()

    if line.startswith("id,"):
        continue

    fields = line.split(",")

    if len(fields) != 6:
        continue

    produit = fields[1]
    quantite = int(fields[3])
    prix = float(fields[4])

    chiffre_affaires = quantite * prix

    print(f"{produit}\t{quantite}\t{chiffre_affaires}")
