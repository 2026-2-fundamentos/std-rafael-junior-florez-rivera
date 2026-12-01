from collections import Counter
import gzip
from pathlib import Path


# Cuenta cuantas filas corresponden a cada letra de la primera columna en orden alfabetico.
def pregunta_02():
    data_path = Path("data/data.csv.gz")
    counts = Counter()

    # Se usa Counter para acumular frecuencias en una sola pasada sobre el archivo.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            letter = line.strip().split("\t")[0]
            counts[letter] += 1

    # Se ordena por clave para garantizar salida determinista en formato de tuplas.
    return sorted(counts.items())
