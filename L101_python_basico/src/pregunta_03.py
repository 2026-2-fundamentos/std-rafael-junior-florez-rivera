from collections import defaultdict
import gzip
from pathlib import Path


# Suma los valores enteros de la segunda columna agrupados por la letra de la primera columna.
def pregunta_03():
    data_path = Path("data/data.csv.gz")
    totals = defaultdict(int)

    # Se inicializa con defaultdict(int) para acumular sin validar existencia previa de la clave.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            totals[columns[0]] += int(columns[1])

    # Se ordena alfabeticamente por letra para cumplir el contrato de la respuesta.
    return sorted(totals.items())
