#!/usr/bin/env python3
# Consulta 4: para cada país calcula:
# - total participants
# - peak month
# - peak month participants
# - average participants per observed month
# - seasonality index = peak month participants / average observed month

import sys
import signal
signal.signal(signal.SIGPIPE, signal.SIG_DFL)

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

current_country = None
month_totals = {}


def fmt_decimal(value, places="0.01"):
    return value.quantize(Decimal(places), rounding=ROUND_HALF_UP)


def emit(country, months):
    if not months:
        return

    total = sum(months.values(), Decimal("0"))
    observed_months = Decimal(len(months))
    average = total / observed_months if observed_months else Decimal("0")

    # Sort tie-breaker: if two months have same participants, choose earliest month string
    peak_month, peak_value = sorted(months.items(), key=lambda item: (-item[1], item[0]))[0]
    seasonality_index = peak_value / average if average != 0 else Decimal("0")

    print("%s\t%s\t%s\t%s\t%s\t%s" % (
        country,
        total,
        peak_month,
        peak_value,
        fmt_decimal(average),
        fmt_decimal(seasonality_index)
    ))


for line in sys.stdin:
    data = line.rstrip("\n").split("\t")
    if len(data) != 3:
        continue

    country, month, value = data
    try:
        participants = Decimal(value)
    except InvalidOperation:
        continue

    if current_country is not None and country != current_country:
        emit(current_country, month_totals)
        month_totals = {}

    current_country = country
    month_totals[month] = month_totals.get(month, Decimal("0")) + participants

if current_country is not None:
    emit(current_country, month_totals)
