#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    try:
        if row[0] == "Academic Year":
            continue

        receiving_city = row[16].strip()
        participants = int(float(row[18]))

        if not receiving_city or receiving_city == "-":
            receiving_city = "UNKNOWN"
        else:
            receiving_city = " ".join(receiving_city.split()).upper()

        print(f"{receiving_city}\t{participants}")

    except Exception:
        continue