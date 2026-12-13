#!/usr/bin/env python3
import sys

categorie_actuelle = None
total_ca = 0.0

for line in sys.stdin:
    line = line.strip()
    categorie, ca = line.split("\t")
    ca = float(ca)

    if categorie_actuelle == categorie:
        total_ca += ca
    else:
        if categorie_actuelle is not None:
            print(f"{categorie_actuelle}\t{total_ca}")

        categorie_actuelle = categorie
        total_ca = ca

if categorie_actuelle is not None:
    print(f"{categorie_actuelle}\t{total_ca}")
