#!/usr/bin/env python3
"""
CONSULTA 2: Número de movilidades por tipo de actividad y sector educativo
"""
import sys
def main():
    current_key = None
    total = 
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            continue
        key, count_str = parts
        try:
            count = int(count_str)
        except ValueError:
            continue
        if current_key == key:
            total += count
        else:
            if current_key is not None:
                # Separar clave compuesta para salida más legible
                activity, sector = current_key.split("|") if "|" in current_key else (current_key, "Unknown")
                print(f"{activity}\t{sector}\t{total}")
            current_key = key
            total = count
    if current_key is not None:
        activity, sector = current_key.split("|") if "|" in current_key else (current_key, "Unknown")
        print(f"{activity}\t{sector}\t{total}")
if __name__ == "__main__":
    main()
