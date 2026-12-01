from pathlib import Path
import pandas as pd


# Agrega a tbl0.tsv la columna suma como resultado de sumar c0 y c2 fila a fila.
def pregunta_08():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    # Se realiza suma vectorizada directamente sobre las columnas numericas.
    dataframe["suma"] = dataframe["c0"] + dataframe["c2"]
    return dataframe
