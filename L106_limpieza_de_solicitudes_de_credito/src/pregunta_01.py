from pathlib import Path
import pandas as pd


# Parsea fechas con formatos mixtos del archivo origen hacia un estandar unico YYYY-MM-DD.
def _standardize_dates(series):
    # Se intenta primero dia/mes/anio y luego anio/mes/dia para cubrir ambos formatos presentes.
    parsed = pd.to_datetime(series, format="%d/%m/%Y", errors="coerce")
    for date_format in ("%Y/%m/%d", "%Y-%m-%d"):
        parsed = parsed.fillna(
            pd.to_datetime(series, format=date_format, errors="coerce")
        )
    return parsed.dt.strftime("%Y-%m-%d")


# Limpia solicitudes_de_credito.csv.gz y guarda la tabla normalizada en submission.
def pregunta_01():
    input_path = Path("data/solicitudes_de_credito.csv.gz")
    output_path = Path("submission/solicitudes_de_credito.csv")

    # Se carga con index_col=0 para descartar la columna de indice sin nombre del archivo crudo.
    dataframe = pd.read_csv(input_path, sep=";", index_col=0)

    # Se conservan faltantes de comuna_ciudadano porque forman parte valida de los datos originales.
    required_columns = [
        column for column in dataframe.columns if column != "comuna_ciudadano"
    ]
    dataframe = dataframe.dropna(subset=required_columns).copy()

    # Se unifican mayusculas y separadores de palabras antes de deduplicar registros equivalentes.
    text_columns = [
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "barrio",
        "línea_credito",
    ]
    for column in text_columns:
        dataframe[column] = (
            dataframe[column]
            .str.lower()
            .str.replace("_", " ", regex=False)
            .str.replace("-", " ", regex=False)
            .str.strip()
        )

    # Se eliminan simbolos de moneda y separadores de miles para almacenar el monto como entero.
    dataframe["monto_del_credito"] = (
        dataframe["monto_del_credito"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
        .astype(float)
        .astype(int)
    )
    dataframe["estrato"] = dataframe["estrato"].astype(int)
    dataframe["fecha_de_beneficio"] = _standardize_dates(
        dataframe["fecha_de_beneficio"].astype(str).str.strip()
    )

    # Se deduplica al final para detectar filas que solo diferian en formato antes de limpiar.
    dataframe = dataframe.drop_duplicates()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    dataframe.to_csv(output_path, sep=";", index=False)
