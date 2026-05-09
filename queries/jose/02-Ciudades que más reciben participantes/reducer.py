#!/usr/bin/env python3
import sys

clave_actual = None
total = 0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        clave, valor = line.rsplit("\t", 1)
        valor = int(float(valor))
    except Exception:
        continue

    if clave_actual == clave:
        total += valor
    else:
        if clave_actual is not None:
            print(f"{clave_actual}\t{total}")

        clave_actual = clave
        total = valor

if clave_actual is not None:
    print(f"{clave_actual}\t{total}")