from collections import defaultdict
import gzip
from pathlib import Path


# Suma todos los valores numericos de la quinta columna agrupados por la letra de la primera columna.
def pregunta_12():
    data_path = Path("data/data.csv.gz")
    totals_by_letter = defaultdict(int)

    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            letter = columns[0]
            # Se suman todos los valores enteros de los pares clave:valor de la fila actual.
            row_sum = sum(int(item.split(":")[1]) for item in columns[4].split(","))
            totals_by_letter[letter] += row_sum

    # Se devuelve el diccionario con claves ordenadas alfabeticamente.
    return dict(sorted(totals_by_letter.items()))
