#!/usr/bin/env python3
import sys

produit_actuel = None
total_quantite = 0
total_ca = 0.0

for line in sys.stdin:
    line = line.strip()
    produit, quantite, ca = line.split("\t")

    quantite = int(quantite)
    ca = float(ca)

    if produit_actuel == produit:
        total_quantite += quantite
        total_ca += ca
    else:
        if produit_actuel is not None:
            print(f"{produit_actuel}\t{total_quantite}\t{total_ca}")

        produit_actuel = produit
        total_quantite = quantite
        total_ca = ca

if produit_actuel is not None:
    print(f"{produit_actuel}\t{total_quantite}\t{total_ca}")
