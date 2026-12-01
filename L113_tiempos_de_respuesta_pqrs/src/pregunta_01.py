from pathlib import Path
import numpy as np
import pandas as pd


# Carga los archivos por canal eliminando filas identicas dentro de cada canal por separado.
def _load_channel_data(data_dir):
    channel_files = {
        "letter": data_dir / "historical_requests_letter.csv.gz",
        "web": data_dir / "historical_requests_web.csv.gz",
    }
    frames = []

    for channel, file_path in channel_files.items():
        # Se deduplica antes de concatenar para conservar registros validos con record_id vacio.
        channel_df = pd.read_csv(file_path).drop_duplicates().copy()
        channel_df["channel"] = channel
        frames.append(channel_df)

    return pd.concat(frames, ignore_index=True)


# Calcula tiempos de respuesta y cumplimiento de plazo de 15 dias habiles para PQRS.
def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    data_dir = Path("data")
    submission_dir = Path("submission")

    dataframe = _load_channel_data(data_dir)
    dataframe["in_date"] = pd.to_datetime(dataframe["in_date"])
    dataframe["out_date"] = pd.to_datetime(dataframe["out_date"])
    dataframe["year"] = dataframe["in_date"].dt.year.astype(int)

    answered_mask = dataframe["out_date"].notna()
    dataframe["answered"] = answered_mask.astype(int)
    dataframe["pending"] = (~answered_mask).astype(int)

    # Se inicializan en NaN para que las medianas consideren unicamente solicitudes respondidas.
    dataframe["calendar_days"] = np.nan
    dataframe["business_days"] = np.nan

    answered_in = dataframe.loc[answered_mask, "in_date"]
    answered_out = dataframe.loc[answered_mask, "out_date"]

    dataframe.loc[answered_mask, "calendar_days"] = (
        answered_out - answered_in
    ).dt.days.astype(float)

    # np.busday_count evalua el intervalo [inicio, fin); desplazar +1 dia implementa (in_date, out_date].
    start_days = answered_in.to_numpy(dtype="datetime64[D]") + np.timedelta64(1, "D")
    end_days = answered_out.to_numpy(dtype="datetime64[D]") + np.timedelta64(1, "D")
    dataframe.loc[answered_mask, "business_days"] = np.busday_count(
        start_days, end_days
    ).astype(float)

    # Las solicitudes pendientes no cumplen plazo y permanecen en el denominador de on_time_rate.
    dataframe["on_time"] = answered_mask & (dataframe["business_days"] <= 15)

    channel_summary = (
        dataframe.groupby("channel", as_index=False)
        .agg(
            requests=("in_date", "size"),
            answered=("answered", "sum"),
            pending=("pending", "sum"),
            median_business_days=("business_days", "median"),
            on_time_rate=("on_time", "mean"),
        )
        .sort_values("channel")
        .reset_index(drop=True)
    )

    yearly_summary = (
        dataframe.groupby(["year", "channel"], as_index=False)
        .agg(
            requests=("in_date", "size"),
            pending=("pending", "sum"),
            on_time_rate=("on_time", "mean"),
        )
        .sort_values(["year", "channel"])
        .reset_index(drop=True)
    )

    # Se usa orden categorico semanal para presentar de lunes a domingo y no alfabeticamente.
    day_order = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    dataframe["day_name"] = pd.Categorical(
        dataframe["day_name"], categories=day_order, ordered=True
    )

    entry_day_summary = (
        dataframe.groupby("day_name", as_index=False, observed=False)
        .agg(
            requests=("in_date", "size"),
            median_calendar_days=("calendar_days", "median"),
            median_business_days=("business_days", "median"),
        )
        .sort_values("day_name")
        .reset_index(drop=True)
    )
    entry_day_summary["day_name"] = entry_day_summary["day_name"].astype(str)

    submission_dir.mkdir(parents=True, exist_ok=True)
    channel_summary.to_csv(submission_dir / "channel_summary.csv", index=False)
    yearly_summary.to_csv(submission_dir / "yearly_summary.csv", index=False)
    entry_day_summary.to_csv(
        submission_dir / "entry_day_summary.csv", index=False
    )

    return channel_summary, yearly_summary, entry_day_summary
