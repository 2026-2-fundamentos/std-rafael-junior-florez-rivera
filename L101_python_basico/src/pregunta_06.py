from collections import defaultdict
import gzip
from pathlib import Path


# Calcula el minimo y maximo por clave dentro de los pares clave:valor de la quinta columna.
def pregunta_06():
    data_path = Path("data/data.csv.gz")
    values_by_key = defaultdict(list)

    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            metrics_field = line.strip().split("\t")[4]
            # Cada registro guarda pares separados por coma que se dividen por dos puntos.
            for item in metrics_field.split(","):
                key, raw_value = item.split(":")
                values_by_key[key].append(int(raw_value))

    # Se entrega (clave, minimo, maximo) ordenado por clave porque el enunciado pide minimo primero.
    return [
        (key, min(values), max(values))
        for key, values in sorted(values_by_key.items())
    ]
