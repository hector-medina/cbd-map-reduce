#!/usr/bin/env python3
"""
CONSULTA 3: Distribución de participantes por género y rol
"""
import sys
def main():
    current_key = None
    total = 0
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
                gender, profile = current_key.split("|") if "|" in current_key else (current_key, "Unknown")
                print(f"{gender}\t{profile}\t{total}")
            current_key = key
            total = count
    if current_key is not None:
        gender, profile = current_key.split("|") if "|" in current_key else (current_key, "Unknown")
        print(f"{gender}\t{profile}\t{total}")
if __name__ == "__main__":
    main()
