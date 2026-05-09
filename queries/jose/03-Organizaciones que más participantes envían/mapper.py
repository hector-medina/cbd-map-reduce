import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    try:
        if row[0] == "Academic Year":
            continue

        sending_organization = row[14].strip()
        participants = int(float(row[18]))

        if not sending_organization or sending_organization == "-":
            sending_organization = "UNKNOWN"
        else:
            sending_organization = " ".join(sending_organization.split()).upper()

        print(f"{sending_organization}\t{participants}")

    except Exception:
        continue