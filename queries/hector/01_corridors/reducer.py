#!/usr/bin/env python3
# Consulta 1: suma participantes por corredor Erasmus

import sys
import signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)

from decimal import Decimal, InvalidOperation

current_key = None
current_total = Decimal("0")


def emit(key, total):
    print("%s\t%s" % (key, total))


for line in sys.stdin:
    data = line.rstrip("\n").split("\t")
    if len(data) != 2:
        continue

    key, value = data
    try:
        participants = Decimal(value)
    except InvalidOperation:
        continue

    if current_key is not None and key != current_key:
        emit(current_key, current_total)
        current_total = Decimal("0")

    current_key = key
    current_total += participants

if current_key is not None:
    emit(current_key, current_total)
