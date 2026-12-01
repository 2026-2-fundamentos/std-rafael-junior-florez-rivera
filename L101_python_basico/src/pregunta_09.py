from collections import Counter
import gzip
from pathlib import Path


# Cuenta cuantas veces aparece cada clave en la quinta columna y devuelve un diccionario ordenado.
def pregunta_09():
    data_path = Path("data/data.csv.gz")
    key_counts = Counter()

    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            metrics_field = line.strip().split("\t")[4]
            # Solo interesa la clave de cada par clave:valor para contabilizar su frecuencia.
            for item in metrics_field.split(","):
                key = item.split(":")[0]
                key_counts[key] += 1

    # Se reconstruye el diccionario en orden alfabetico para mantener claves deterministas.
    return dict(sorted(key_counts.items()))
