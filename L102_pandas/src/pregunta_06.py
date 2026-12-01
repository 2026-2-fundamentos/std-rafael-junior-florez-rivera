from pathlib import Path
import pandas as pd


# Retorna los valores unicos de c4 en tbl1.tsv convertidos a mayusculas y ordenados.
def pregunta_06():
    dataframe = pd.read_csv(Path("data/tbl1.tsv"), sep="\t")
    # Se normaliza a mayusculas antes de ordenar para cumplir con el formato requerido.
    return sorted(dataframe["c4"].str.upper().unique().tolist())
