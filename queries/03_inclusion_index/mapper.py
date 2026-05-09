#!/usr/bin/env python3
# Consulta 3: Índice de inclusión Erasmus por sector educativo
# Key: Field
# Value: total participants, participants with fewer opportunities

import sys
import csv
import signal
from decimal import Decimal, InvalidOperation

signal.signal(signal.SIGPIPE, signal.SIG_DFL)

FIELD = 4
FEWER_OPPORTUNITIES = 10
PARTICIPANTS = 18
EXPECTED_COLUMNS = 19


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


def parse_fewer_opportunities(value):
    """
    Convierte el campo Fewer Opportunities a un valor lógico.

    En el dataset normalmente aparece como:
    1 -> participante con menos oportunidades
    0 -> participante sin menos oportunidades
    """

    value = clean(value).lower()

    if value in ("1", "yes", "true", "y", "si", "sí"):
        return True

    if value in ("0", "no", "false", "n"):
        return False

    return None


reader = csv.reader(sys.stdin)

for data in reader:
    # Ignoramos filas incompletas
    if len(data) < EXPECTED_COLUMNS:
        continue

    # Ignoramos cabecera
    if clean(data[0]) == "Academic Year":
        continue

    field = clean(data[FIELD])
    participants = parse_decimal(data[PARTICIPANTS])
    fewer_opportunities = parse_fewer_opportunities(data[FEWER_OPPORTUNITIES])

    # Ignoramos sectores vacíos o no válidos
    if field == "" or field == "-":
        continue

    # Ignoramos participantes vacíos, erróneos o sin sentido
    if participants is None or participants <= 0:
        continue

    # Ignoramos valores no reconocibles en Fewer Opportunities
    if fewer_opportunities is None:
        continue

    if fewer_opportunities:
        fewer_participants = participants
    else:
        fewer_participants = Decimal("0")

    # Salida intermedia para Hadoop Streaming:
    # sector    total_participantes    participantes_menos_oportunidades
    print("%s\t%s\t%s" % (field, participants, fewer_participants))