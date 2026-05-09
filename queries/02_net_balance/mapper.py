#!/usr/bin/env python3
# Consulta 2: Saldo neto de movilidad por país
# Emitimos dos registros por fila:
#   Receiving Country -> R -> received participants
#   Sending Country   -> S -> sent participants

import sys
import csv
import signal
from decimal import Decimal, InvalidOperation

signal.signal(signal.SIGPIPE, signal.SIG_DFL)

SENDING_COUNTRY = 12
RECEIVING_COUNTRY = 15
PARTICIPANTS = 18
EXPECTED_COLUMNS = 19

# Normalización de países con nombres duplicados en el dataset.
COUNTRY_CANONICAL = {
    "CD": "Democratic Republic of the Congo",
    "CN": "China",
    "CV": "Cabo Verde",
    "IR": "Iran",
    "KR": "South Korea",
    "MD": "Moldova",
    "MK": "North Macedonia",
    "RU": "Russia",
    "TR": "Turkey",
    "TZ": "Tanzania",
    "US": "United States",
    "VN": "Vietnam",
    "XK": "Kosovo",
}


def clean(value):
    return value.strip()


def parse_decimal(value):
    value = clean(value)

    if value == "" or value == "-":
        return None

    try:
        return Decimal(value)
    except InvalidOperation:
        return None


def normalize_country(value):
    """
    Convierte países repetidos a una forma común.

    Ejemplos:
    CN - China
    CN - China (People's Republic of)
    pasan a:
    CN - China
    """

    value = clean(value)

    if value == "" or value == "-":
        return None

    if " - " in value:
        code, name = value.split(" - ", 1)
        code = code.strip().upper()
        name = name.strip()

        canonical_name = COUNTRY_CANONICAL.get(code, name)

        return f"{code} - {canonical_name}"

    return value


reader = csv.reader(sys.stdin)

for data in reader:
    if len(data) < EXPECTED_COLUMNS:
        continue

    if data[0] == "Academic Year":
        continue

    sending_country = normalize_country(data[SENDING_COUNTRY])
    receiving_country = normalize_country(data[RECEIVING_COUNTRY])
    participants = parse_decimal(data[PARTICIPANTS])

    if sending_country is None or receiving_country is None:
        continue

    if participants is None:
        continue

    # Ignoramos filas con 0 participantes.
    if participants <= 0:
        continue

    # País receptor: suma participantes recibidos
    print("%s\tR\t%s" % (receiving_country, participants))

    # País emisor: suma participantes enviados
    print("%s\tS\t%s" % (sending_country, participants))