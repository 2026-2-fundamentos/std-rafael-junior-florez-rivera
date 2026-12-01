from collections import defaultdict
import gzip
from pathlib import Path


# Obtiene el valor maximo y minimo de la segunda columna para cada letra de la primera columna.
def pregunta_05():
    data_path = Path("data/data.csv.gz")
    values_by_letter = defaultdict(list)

    # Se agrupan los valores por letra para calcular maximo y minimo de forma clara al final.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            values_by_letter[columns[0]].append(int(columns[1]))

    # Se retorna (letra, maximo, minimo) ordenado alfabeticamente segun el orden solicitado.
    return [
        (letter, max(values), min(values))
        for letter, values in sorted(values_by_letter.items())
    ]
