from pathlib import Path
import pandas as pd


# Consolida los archivos comprimidos de campanas, limpia sus campos y genera las tres tablas de entrega.
def clean_campaign_data() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    data_dir = Path("data")
    submission_dir = Path("submission")

    # Se leen los archivos en orden determinista y se descarta la columna de indice sin nombre.
    csv_files = sorted(data_dir.glob("bank-marketing-campaing-*.csv.gz"))
    raw_frames = [pd.read_csv(path, index_col=0) for path in csv_files]
    dataframe = pd.concat(raw_frames, ignore_index=True)

    # Se ordena por client_id para que las tres tablas compartan exactamente el mismo orden de filas.
    dataframe = dataframe.sort_values("client_id").reset_index(drop=True)

    client = dataframe[
        [
            "client_id",
            "age",
            "job",
            "marital",
            "education",
            "credit_default",
            "mortgage",
        ]
    ].copy()
    # Se normalizan signos en job y education para unificar etiquetas categoricas.
    client["job"] = (
        client["job"]
        .str.replace(".", "", regex=False)
        .str.replace("-", "_", regex=False)
    )
    client["education"] = (
        client["education"]
        .str.replace(".", "_", regex=False)
        .replace("unknown", pd.NA)
    )
    # Se binarizan las banderas crediticias para facilitar el modelado analitico posterior.
    client["credit_default"] = (client["credit_default"] == "yes").astype(int)
    client["mortgage"] = (client["mortgage"] == "yes").astype(int)

    campaign = dataframe[
        [
            "client_id",
            "number_contacts",
            "contact_duration",
            "previous_campaign_contacts",
            "previous_outcome",
            "campaign_outcome",
        ]
    ].copy()
    campaign["previous_outcome"] = (
        campaign["previous_outcome"] == "success"
    ).astype(int)
    campaign["campaign_outcome"] = (
        campaign["campaign_outcome"] == "yes"
    ).astype(int)
    # Se combina el anio fijo 2022 con mes abreviado en ingles y dia para construir fecha ISO.
    raw_date = (
        "2022-"
        + dataframe["month"].astype(str)
        + "-"
        + dataframe["day"].astype(str)
    )
    campaign["last_contact_date"] = pd.to_datetime(
        raw_date, format="%Y-%b-%d"
    ).dt.strftime("%Y-%m-%d")

    economics = dataframe[
        [
            "client_id",
            "cons_price_idx",
            "euribor_three_months",
        ]
    ].copy()

    submission_dir.mkdir(parents=True, exist_ok=True)
    client.to_csv(submission_dir / "client.csv", index=False)
    campaign.to_csv(submission_dir / "campaign.csv", index=False)
    economics.to_csv(submission_dir / "economics.csv", index=False)

    return client, campaign, economics
