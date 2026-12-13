#!/usr/bin/env python3
import sys

produit_actuel = None
total_quantite = 0

for line in sys.stdin:
    line = line.strip()
    produit, quantite = line.split("\t")
    quantite = int(quantite)

    if produit_actuel == produit:
        total_quantite += quantite
    else:
        if produit_actuel is not None:
            print(f"{produit_actuel}\t{total_quantite}")

        produit_actuel = produit
        total_quantite = quantite

if produit_actuel is not None:
    print(f"{produit_actuel}\t{total_quantite}")
