from pathlib import Path
import pandas as pd


# Agrupa tbl1.tsv por c0 concatenando las letras ordenadas de c4 separadas por coma.
def pregunta_11():
    dataframe = pd.read_csv(Path("data/tbl1.tsv"), sep="\t")
    # Se ordena por c0 y c4 para asegurar filas ascendentes y letras en orden alfabetico.
    ordered = dataframe.sort_values(["c0", "c4"])
    return ordered.groupby("c0", as_index=False)["c4"].agg(",".join)
