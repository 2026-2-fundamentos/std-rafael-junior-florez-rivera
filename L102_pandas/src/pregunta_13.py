from pathlib import Path
import pandas as pd


# Combina tbl0.tsv y tbl2.tsv por c0 para sumar c5b por cada categoria de c1.
def pregunta_13():
    tbl0 = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    tbl2 = pd.read_csv(Path("data/tbl2.tsv"), sep="\t")
    # Se hace merge interno por c0 para asociar cada registro de c5b con su categoria c1.
    merged = pd.merge(tbl0, tbl2, on="c0")
    return merged.groupby("c1")["c5b"].sum()
