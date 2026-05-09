#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    try:
        # Saltar cabecera
        if row[0] == "Academic Year":
            continue

        sending_city = row[13].strip()
        participants = int(float(row[18]))

        if not sending_city or sending_city == "-":
            sending_city = "Unknown"
        else:
            # Normalizar ciudad:
            # - quitar espacios extra
            # - convertir a mayúsculas para unir casos como Berlin / BERLIN
            sending_city = " ".join(sending_city.split()).upper()

        print(f"{sending_city}\t{participants}")

    except Exception:
        continue