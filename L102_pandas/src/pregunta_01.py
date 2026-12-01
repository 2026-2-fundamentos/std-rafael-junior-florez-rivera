from pathlib import Path
import pandas as pd


# Retorna la cantidad de filas de tbl0.tsv usando el shape del DataFrame.
def pregunta_01():
    # Se lee con separador de tabulador porque los archivos fuente estan en formato TSV.
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    return int(dataframe.shape[0])
