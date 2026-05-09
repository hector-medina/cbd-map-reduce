#!/usr/bin/env python3
"""
CONSULTA 1: Total de participantes por país de destino
REDUCER: Recibe pares (país_destino, participantes) ordenados por clave
         y emite (país_destino, total_participantes)

Hadoop garantiza que las claves llegan ordenadas y agrupadas.
"""

import sys

def main():
    current_country = None
    total_participants = 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        parts = line.split("\t")
        if len(parts) != 2:
            continue

        country, count_str = parts

        try:
            count = int(count_str)
        except ValueError:
            continue

        if current_country == country:
            # Misma clave: acumular
            total_participants += count
        else:
            # Nueva clave: emitir resultado anterior
            if current_country is not None:
                print(f"{current_country}\t{total_participants}")
            current_country = country
            total_participants = count

    # Emitir el último grupo
    if current_country is not None:
        print(f"{current_country}\t{total_participants}")

if __name__ == "__main__":
    main()
