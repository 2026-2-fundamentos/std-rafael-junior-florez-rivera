from pathlib import Path
import pandas as pd


# Retorna la cantidad de columnas de tbl0.tsv como entero estandar de Python.
def pregunta_02():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    return int(dataframe.shape[1])
