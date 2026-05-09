#!/usr/bin/env python3
# Consulta 3: calcula % de participantes con fewer opportunities por sector
# Output: Field, total participants, fewer opportunities participants, inclusion percentage

import sys
import signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

current_field = None
total_participants = Decimal("0")
fewer_total = Decimal("0")


def percentage(fewer, total):
    if total == 0:
        return Decimal("0.00")
    return ((fewer / total) * Decimal("100")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def emit(field, total, fewer):
    pct = percentage(fewer, total)
    print("%s\t%s\t%s\t%s%%" % (field, total, fewer, pct))


for line in sys.stdin:
    data = line.rstrip("\n").split("\t")
    if len(data) != 3:
        continue

    field, total_value, fewer_value = data
    try:
        total = Decimal(total_value)
        fewer = Decimal(fewer_value)
    except InvalidOperation:
        continue

    if current_field is not None and field != current_field:
        emit(current_field, total_participants, fewer_total)
        total_participants = Decimal("0")
        fewer_total = Decimal("0")

    current_field = field
    total_participants += total
    fewer_total += fewer

if current_field is not None:
    emit(current_field, total_participants, fewer_total)
