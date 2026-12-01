from collections import Counter
import gzip
from pathlib import Path


# Cuenta la cantidad de registros por mes extraido de la fecha en la tercera columna.
def pregunta_04():
    data_path = Path("data/data.csv.gz")
    month_counts = Counter()

    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            date_text = line.strip().split("\t")[2]
            # Se extrae el segundo segmento de YYYY-MM-DD para preservar el mes de dos digitos.
            month = date_text.split("-")[1]
            month_counts[month] += 1

    # El orden lexicografico coincide con el orden cronologico al tener dos digitos por mes.
    return sorted(month_counts.items())
