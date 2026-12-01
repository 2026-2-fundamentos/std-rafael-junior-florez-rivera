from pathlib import Path
import pandas as pd


# Cuenta la cantidad de registros por categoria de c1 en tbl0.tsv.
def pregunta_03():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    # Se usa groupby con size porque ordena automaticamente el indice c1 alfabeticamente.
    return dataframe.groupby("c1").size()
