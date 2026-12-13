#!/usr/bin/env python3
import sys

categorie_actuelle = None
total_quantite = 0

for line in sys.stdin:
    line = line.strip()
    categorie, quantite = line.split("\t")
    quantite = int(quantite)

    if categorie_actuelle == categorie:
        total_quantite += quantite
    else:
        if categorie_actuelle is not None:
            print(f"{categorie_actuelle}\t{total_quantite}")

        categorie_actuelle = categorie
        total_quantite = quantite

if categorie_actuelle is not None:
    print(f"{categorie_actuelle}\t{total_quantite}")
