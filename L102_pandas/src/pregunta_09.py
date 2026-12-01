from pathlib import Path
import pandas as pd


# Agrega a tbl0.tsv la columna year extrayendo los primeros cuatro caracteres de la fecha c3.
def pregunta_09():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    # Se toma el prefijo de texto para evitar errores con fechas invalidas y mantener tipo string.
    dataframe["year"] = dataframe["c3"].str.slice(0, 4)
    return dataframe
