#!/usr/bin/env python3
"""
CONSULTA 4: Duración media de movilidad por tipo de actividad
"""
import sys
def main():
    for line in sys.stdin:
        line = line.strip()
        if line.startswith("Academic Year") or not line:
            continue
        fields = line.split(";")
        if len(fields) < 4:
            continue
        duration_raw = fields[2].strip()
        activity     = fields[3].strip()
        if not activity or activity == "-":
            continue
        try:
            duration = int(duration_raw)
        except ValueError:
            continue
        # Solo duraciones positivas tienen sentido para la media
        if duration < 0:
            continue
        activity_code = activity.split(" - ")[0].strip()
        # Emitir suma parcial y conteo parcial separados por "#"
        print(f"{activity_code}\t{duration}#1")
if __name__ == "__main__":
    main()
