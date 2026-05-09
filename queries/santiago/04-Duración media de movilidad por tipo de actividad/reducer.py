#!/usr/bin/env python3
"""
CONSULTA 4: Duración media de movilidad por tipo de actividad
"""
import sys
def main():
    current_key  = None
    total_sum    = 0
    total_count  = 0
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            continue
        key, value = parts
        # Descomponer "suma#conteo"
        if "#" not in value:
            continue
        sum_str, count_str = value.split("#", 1)
        try:
            partial_sum   = int(sum_str)
            partial_count = int(count_str)
        except ValueError:
            continue
        if current_key == key:
            total_sum   += partial_sum
            total_count += partial_count
        else:
            if current_key is not None and total_count > 0:
                mean_duration = round(total_sum / total_count, 2)
                print(f"{current_key}\t{total_count}\t{mean_duration}")
            current_key  = key
            total_sum    = partial_sum
            total_count  = partial_count
    # Último grupo
    if current_key is not None and total_count > 0:
        mean_duration = round(total_sum / total_count, 2)
        print(f"{current_key}\t{total_count}\t{mean_duration}")
if __name__ == "__main__":
    main()
