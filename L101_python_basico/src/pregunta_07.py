from collections import defaultdict
import gzip
from pathlib import Path


# Agrupa las letras de la primera columna por cada valor entero de la segunda conservando el orden.
def pregunta_07():
    data_path = Path("data/data.csv.gz")
    letters_by_value = defaultdict(list)

    # Se usa una lista para preservar repeticiones y el orden exacto de aparicion en el archivo.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            letters_by_value[int(columns[1])].append(columns[0])

    # Se ordena numericamente por el valor entero de la clave.
    return sorted(letters_by_value.items())
