#!/usr/bin/env python3
# Consulta 4: Estacionalidad por país de destino
# Key: Receiving Country
# Value: Mobility Start Month, Actual Participants

import sys
import csv
import signal
from decimal import Decimal, InvalidOperation

signal.signal(signal.SIGPIPE, signal.SIG_DFL)

MOBILITY_START_MONTH = 1
RECEIVING_COUNTRY = 15
PARTICIPANTS = 18
EXPECTED_COLUMNS = 19

# Normalización de países con nombres duplicados en el dataset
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
    return value.strip().replace("\ufeff", "")


def parse_decimal(value):
    value = clean(value)

    if value == "" or value == "-":
        return None

    try:
        return Decimal(value)
    except InvalidOperation:
        return None


def normalize_country(value):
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


def normalize_month(value):
    """
    El dataset usa meses con formato YYYY-MM, por ejemplo:
    2022-10

    Se valida que el formato sea correcto y que el mes esté entre 01 y 12.
    """

    value = clean(value)

    if value == "" or value == "-":
        return None

    parts = value.split("-")

    if len(parts) != 2:
        return None

    year, month = parts

    if not year.isdigit() or not month.isdigit():
        return None

    if len(year) != 4 or len(month) != 2:
        return None

    month_number = int(month)

    if month_number < 1 or month_number > 12:
        return None

    return value


reader = csv.reader(sys.stdin)

for data in reader:
    # Ignoramos filas incompletas
    if len(data) < EXPECTED_COLUMNS:
        continue

    # Ignoramos cabecera
    if clean(data[0]) == "Academic Year":
        continue

    month = normalize_month(data[MOBILITY_START_MONTH])
    receiving_country = normalize_country(data[RECEIVING_COUNTRY])
    participants = parse_decimal(data[PARTICIPANTS])

    # Ignoramos meses o países vacíos/no válidos
    if month is None or receiving_country is None:
        continue

    # Ignoramos participantes vacíos, erróneos o sin sentido
    if participants is None or participants <= 0:
        continue

    # Salida intermedia para Hadoop Streaming:
    # país_destino    mes_inicio    participantes
    print("%s\t%s\t%s" % (receiving_country, month, participants))