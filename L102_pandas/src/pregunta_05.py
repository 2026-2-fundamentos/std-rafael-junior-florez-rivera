from pathlib import Path
import pandas as pd


# Obtiene el valor maximo de la columna c2 por cada categoria de c1 en tbl0.tsv.
def pregunta_05():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    return dataframe.groupby("c1")["c2"].max()
