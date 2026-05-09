#!/usr/bin/env python3
"""
CONSULTA 1: Total de participantes por país de destino
"""
import sys
# Diccionario de normalización: nombre_en_dataset -> nombre_canónico
COUNTRY_NORMALIZE = {
    # CD
    "CD - Congo (Democratic Republic of)":       "CD - Congo (Dem. Rep.)",
    "CD - Democratic Republic of the Congo":     "CD - Congo (Dem. Rep.)",
    # CN
    "CN - China":                                "CN - China",
    "CN - China (People's Republic of)":         "CN - China",
    # CV
    "CV - Cabo Verde":                           "CV - Cabo Verde",
    "CV - Cape Verde":                           "CV - Cabo Verde",
    # IR
    "IR - Iran":                                 "IR - Iran",
    "IR - Iran (Islamic Republic of)":           "IR - Iran",
    # KR
    "KR - Korea (Republic of)":                 "KR - South Korea",
    "KR - South Korea":                          "KR - South Korea",
    # MD
    "MD - Moldova (Republic of)":               "MD - Moldova",
    "MD - Republic of Moldova":                 "MD - Moldova",
    # MK
    "MK - North Macedonia":                     "MK - North Macedonia",
    "MK - The Republic of North Macedonia":     "MK - North Macedonia",
    # RU
    "RU - Russia":                              "RU - Russia",
    "RU - Russian Federation":                  "RU - Russia",
    # TR  (Trkiye = Türkiye, errata en el dataset)
    "TR - Turkey":                              "TR - Turkey",
    "TR - Trkiye":                              "TR - Turkey",
    # TZ
    "TZ - Tanzania":                            "TZ - Tanzania",
    "TZ - Tanzania (United Republic of)":       "TZ - Tanzania",
    # US
    "US - United States":                       "US - United States",
    "US - United States of America":            "US - United States",
    # VN
    "VN - Viet Nam":                            "VN - Viet Nam",
    "VN - Vietnam":                             "VN - Viet Nam",
    # XK
    "XK - Kosovo":                              "XK - Kosovo",
    "XK - Kosovo * UN resolution":              "XK - Kosovo",
}

def normalize(country: str) -> str:
    """Devuelve el nombre canónico si existe en el mapa, si no devuelve el original."""
    return COUNTRY_NORMALIZE.get(country, country)

def main():
    for line in sys.stdin:
        line = line.strip()

        if line.startswith("Academic Year") or not line:
            continue

        fields = line.split(";")

        if len(fields) < 19:
            continue

        receiving_country = fields[15].strip()
        participants_raw  = fields[18].strip()

        if not receiving_country or receiving_country == "-":
            continue

        try:
            participants = int(participants_raw)
        except ValueError:
            continue

        # Normalizar nombre del país antes de emitir
        receiving_country = normalize(receiving_country)

        print(f"{receiving_country}\t{participants}")

if __name__ == "__main__":
    main()

