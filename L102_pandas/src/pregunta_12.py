from pathlib import Path
import pandas as pd


# Construye por cada c0 una cadena ordenada de pares c5a:c5b unidos por coma desde tbl2.tsv.
def pregunta_12():
    dataframe = pd.read_csv(Path("data/tbl2.tsv"), sep="\t")
    # Se compone c5 antes de ordenar para que el orden alfabetico aplique sobre el texto completo.
    dataframe["c5"] = dataframe["c5a"] + ":" + dataframe["c5b"].astype(str)
    ordered = dataframe.sort_values(["c0", "c5"])
    return ordered.groupby("c0", as_index=False)["c5"].agg(",".join)
