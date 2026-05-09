#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    try:
        if row[0] == "Academic Year":
            continue

        sending_country = row[12].strip()
        receiving_country = row[15].strip()
        participants = int(float(row[18]))

        if not sending_country or not receiving_country:
            continue

        sending_country = " ".join(sending_country.split()).upper()
        receiving_country = " ".join(receiving_country.split()).upper()

        if sending_country == receiving_country:
            mobility_type = "NATIONAL"
        else:
            mobility_type = "INTERNATIONAL"

        print(f"{mobility_type}\t{participants}")

    except Exception:
        continue