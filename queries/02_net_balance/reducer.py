#!/usr/bin/env python3
# Consulta 2: calcula recibidos, enviados y saldo neto por país
# Saldo = recibidos - enviados

import sys
import signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)

from decimal import Decimal, InvalidOperation

current_country = None
received_total = Decimal("0")
sent_total = Decimal("0")


def emit(country, received, sent):
    balance = received - sent
    print("%s\t%s\t%s\t%s" % (country, received, sent, balance))


for line in sys.stdin:
    data = line.rstrip("\n").split("\t")
    if len(data) != 3:
        continue

    country, movement_type, value = data
    try:
        participants = Decimal(value)
    except InvalidOperation:
        continue

    if current_country is not None and country != current_country:
        emit(current_country, received_total, sent_total)
        received_total = Decimal("0")
        sent_total = Decimal("0")

    current_country = country

    if movement_type == "R":
        received_total += participants
    elif movement_type == "S":
        sent_total += participants

if current_country is not None:
    emit(current_country, received_total, sent_total)
