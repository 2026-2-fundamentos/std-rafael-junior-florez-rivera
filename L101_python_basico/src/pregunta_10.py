import gzip
from pathlib import Path


# Construye una tupla por fila con la letra y el conteo de elementos en las columnas cuatro y cinco.
def pregunta_10():
    data_path = Path("data/data.csv.gz")
    result = []

    # Se conserva el orden secuencial de las filas del archivo sin reagrupar.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            letter = columns[0]
            code_count = len(columns[3].split(","))
            metric_count = len(columns[4].split(","))
            result.append((letter, code_count, metric_count))

    return result
