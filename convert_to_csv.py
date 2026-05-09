#!/usr/bin/env python3

import pandas as pd

input_file = "Erasmus-KA1-Mobility-Data-2022.xlsx"
output_file = "Erasmus-KA1-Mobility-Data-2022.csv"

df = pd.read_excel(input_file)

# Sustituimos NaN por "-"
df = df.fillna("-")

# Convertimos todo a texto y limpiamos posibles saltos de línea internos
df = df.astype(str)
df = df.replace({r"\r": " ", r"\n": " "}, regex=True)

# Generamos CSV
df.to_csv(output_file, index=False)

print(f"Archivo generado: {output_file}")