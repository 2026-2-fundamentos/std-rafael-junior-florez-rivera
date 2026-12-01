import gzip
from pathlib import Path


# Calcula la suma total de la segunda columna del archivo comprimido usando solo biblioteca estandar.
def pregunta_01():
    data_path = Path("data/data.csv.gz")
    total = 0

    # Se abre en modo texto UTF-8 para leer linea por linea sin descomprimir en disco.
    with gzip.open(data_path, mode="rt", encoding="utf-8") as file:
        for line in file:
            # Se separa por tabulador porque el archivo no tiene encabezado y usa TSV.
            columns = line.strip().split("\t")
            total += int(columns[1])

    return total
