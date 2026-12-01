from pathlib import Path
import pandas as pd


# Calcula el promedio de la columna c2 para cada categoria de c1 en tbl0.tsv.
def pregunta_04():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    # groupby ordena las claves de c1 por defecto y calcula el promedio de forma vectorizada.
    return dataframe.groupby("c1")["c2"].mean()
