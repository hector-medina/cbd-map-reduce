#!/usr/bin/env python3
"""
CONSULTA 2: Número de movilidades por tipo de actividad y sector educativo
"""
import sys
# Normalización de nombres de actividad
ACTIVITY_NORMALIZE = {
    # Job shadowing
    "Job Shadowing":                                                    "SM-JOB-SHDW",
    # Cursos y formación estructurada
    "Structured Courses/Training Events":                               "SM-COUR-TRAIN",
    "Staff training abroad":                                            "SM-COUR-TRAIN",
    # Asignaciones docentes/formación
    "Teaching/training assignments abroad":                             "SM-TTA",
    "Training/teaching assignments abroad":                             "SM-TTA",
    # Movilidad VET learners
    "Mobility of VET learners (2 weeks up to 3 months)":               "LM-SHORT-VET",
    # Higher Education — staff (entre países programa)
    "Staff mobility for teaching between Programme Countries":          "HE-STA",
    "Staff mobility for training between Programme Countries":          "HE-STT",
    # Higher Education — staff (con países socios)
    "Staff mobility for Teaching To/From Partner Countries":            "HE-SM-STA",
    "Staff mobility for Training To/From Partner Countries":            "HE-SM-STT",
    # Higher Education — estudiantes estudios (entre países programa)
    "Student mobility for studies between Programme Countries":         "HE-SMS",
    # Higher Education — estudiantes estudios (con países socios)
    "Student mobility for Studies To/From Partner Countries":           "HE-LM-SMS",
    # Higher Education — estudiantes prácticas (entre países programa)
    "Student mobility for traineeships between Programme Countries":    "HE-SMT",
    # Higher Education — estudiantes prácticas (con países socios)
    "Student mobility for traineeships To/From Partner Countries":      "HE-LM-SMT",
    # Youth
    "Youth Exchanges":                                                  "LM-EXCH-P",
    "Mobility of youth workers":                                        "SM-PDA-P",
    "Advance Planning Visit":                                           "OA-PREP-VIS",
}

def normalize_activity(raw: str) -> str:
    """
    1. Extrae el código si el formato es 'CODIGO - Descripcion'
    2. Si no tiene ese formato, busca en el diccionario de normalización
    3. Si no está en el diccionario, devuelve el valor tal cual
    """
    if " - " in raw:
        # Formato estándar: tomar solo el código antes del guion
        return raw.split(" - ")[0].strip()
    # Formato antiguo con nombre largo: buscar en el mapa
    return ACTIVITY_NORMALIZE.get(raw, raw)


def main():
    for line in sys.stdin:
        line = line.strip()
        if line.startswith("Academic Year") or not line:
            continue
        fields = line.split(";")
        if len(fields) < 5:
            continue
        activity = fields[3].strip()
        sector   = fields[4].strip()
        if not activity or activity == "-":
            continue
        if not sector or sector == "-":
            sector = "Unknown"
        activity_code = normalize_activity(activity)
        key = f"{activity_code}|{sector}"
        print(f"{key}\t1")
if __name__ == "__main__":
    main()
