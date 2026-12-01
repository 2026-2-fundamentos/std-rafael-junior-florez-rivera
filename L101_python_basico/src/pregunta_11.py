from collections import defaultdict
import gzip
from pathlib import Path


# Suma la segunda columna para cada codigo presente en la cuarta columna del archivo.
def pregunta_11():
    data_path = Path("data/data.csv.gz")
    totals_by_code = defaultdict(int)

    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            value = int(columns[1])
            # Cada codigo listado en la fila recibe el aporte completo de la columna numerica.
            for code in columns[3].split(","):
                totals_by_code[code] += value

    # Se ordenan las claves alfabeticamente para cumplir con la estructura esperada.
    return dict(sorted(totals_by_code.items()))
