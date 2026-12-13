#!/usr/bin/env python3
import sys

date_actuelle = None
total_ca = 0.0

for line in sys.stdin:
    line = line.strip()
    date, ca = line.split("\t")
    ca = float(ca)

    if date_actuelle == date:
        total_ca += ca
    else:
        if date_actuelle is not None:
            print(f"{date_actuelle}\t{total_ca}")

        date_actuelle = date
        total_ca = ca

if date_actuelle is not None:
    print(f"{date_actuelle}\t{total_ca}")
