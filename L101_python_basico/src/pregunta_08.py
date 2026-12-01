from collections import defaultdict
import gzip
from pathlib import Path


# Agrupa las letras unicas ordenadas alfabeticamente asociadas a cada valor de la segunda columna.
def pregunta_08():
    data_path = Path("data/data.csv.gz")
    letters_by_value = defaultdict(set)

    # Se usa un conjunto para eliminar duplicados de letras por cada valor numerico.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            columns = line.strip().split("\t")
            letters_by_value[int(columns[1])].add(columns[0])

    # Se ordenan tanto las claves numericas como las listas de letras resultantes.
    return [
        (value, sorted(letters))
        for value, letters in sorted(letters_by_value.items())
    ]
