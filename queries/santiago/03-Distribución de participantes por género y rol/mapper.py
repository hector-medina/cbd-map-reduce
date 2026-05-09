#!/usr/bin/env python3
"""
CONSULTA 3: Distribución de participantes por género y rol (STAFF vs LEARNERS)
"""
import sys

def main():
    for line in sys.stdin:
        line = line.strip()
        if line.startswith("Academic Year") or not line:
            continue
        fields = line.split(";")
        if len(fields) < 19:
            continue
        gender           = fields[8].strip()
        profile          = fields[9].strip()
        participants_raw = fields[18].strip()

        if not gender or gender == "-":
            gender = "Undefined"
        else:
            gender = gender.capitalize()

        # Normalizar perfil — todo a mayúsculas y unificar variantes
        if not profile or profile == "-":
            continue
        profile = profile.strip().upper()
        if profile == "LEARNER":
            profile = "LEARNERS"

        try:
            participants = int(participants_raw)
        except ValueError:
            continue

        key = f"{gender}|{profile}"
        print(f"{key}\t{participants}")

if __name__ == "__main__":
    main()
