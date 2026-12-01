from pathlib import Path
import pandas as pd


# Construye una tabla indexada por c1 con los valores de c2 ordenados y separados por dos puntos.
def pregunta_10():
    dataframe = pd.read_csv(Path("data/tbl0.tsv"), sep="\t")
    # Se ordena antes de agrupar para garantizar orden numerico ascendente en cada grupo.
    ordered = dataframe.sort_values(["c1", "c2"])
    # Se convierte a DataFrame con to_frame para conservar c1 como indice y c2 como unica columna.
    return (
        ordered.groupby("c1")["c2"]
        .apply(lambda values: ":".join(values.astype(str)))
        .to_frame()
    )
