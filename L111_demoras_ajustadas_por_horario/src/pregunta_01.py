from pathlib import Path
import pandas as pd


# Calcula tasas nacionales horarias y demoras ajustadas indirectamente por aerolinea.
def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame]:
    input_path = Path("data/flights_by_carrier_day_hour.csv.gz")
    submission_dir = Path("submission")

    dataframe = pd.read_csv(input_path)

    # Se agregan vuelos nacionales por hora programada para construir el referente de ajuste.
    hourly_delay_rates = (
        dataframe.groupby("scheduled_departure_hour", as_index=False)
        .agg(
            operated_flights=("operated_flights", "sum"),
            delayed_departure_15_flights=("delayed_departure_15_flights", "sum"),
        )
        .sort_values("scheduled_departure_hour")
        .reset_index(drop=True)
    )
    hourly_delay_rates["scheduled_departure_hour"] = hourly_delay_rates[
        "scheduled_departure_hour"
    ].astype(int)
    hourly_delay_rates["operated_flights"] = hourly_delay_rates[
        "operated_flights"
    ].astype(int)
    hourly_delay_rates["delayed_departure_15_flights"] = hourly_delay_rates[
        "delayed_departure_15_flights"
    ].astype(int)
    hourly_delay_rates["delay_rate"] = (
        hourly_delay_rates["delayed_departure_15_flights"]
        / hourly_delay_rates["operated_flights"]
    )

    # Se cruzan los vuelos por aerolinea y hora con la tasa nacional horaria para estimar demoras esperadas.
    carrier_hourly = dataframe.groupby(
        ["reporting_airline", "scheduled_departure_hour"], as_index=False
    ).agg(
        operated_flights=("operated_flights", "sum"),
        delayed_departure_15_flights=("delayed_departure_15_flights", "sum"),
    )
    carrier_hourly = carrier_hourly.merge(
        hourly_delay_rates[["scheduled_departure_hour", "delay_rate"]].rename(
            columns={"delay_rate": "national_delay_rate"}
        ),
        on="scheduled_departure_hour",
        how="left",
    )
    carrier_hourly["expected_delayed_flights"] = (
        carrier_hourly["operated_flights"] * carrier_hourly["national_delay_rate"]
    )

    carrier_adjusted_delays = carrier_hourly.groupby(
        "reporting_airline", as_index=False
    ).agg(
        operated_flights=("operated_flights", "sum"),
        delayed_departure_15_flights=("delayed_departure_15_flights", "sum"),
        expected_delayed_flights=("expected_delayed_flights", "sum"),
    )

    # Se restringe el ranking a aerolineas con al menos 100000 vuelos operados para evitar ruido muestral.
    carrier_adjusted_delays = carrier_adjusted_delays.loc[
        carrier_adjusted_delays["operated_flights"] >= 100000
    ].copy()
    carrier_adjusted_delays["operated_flights"] = carrier_adjusted_delays[
        "operated_flights"
    ].astype(int)
    carrier_adjusted_delays["delayed_departure_15_flights"] = (
        carrier_adjusted_delays["delayed_departure_15_flights"].astype(int)
    )
    carrier_adjusted_delays["delay_rate"] = (
        carrier_adjusted_delays["delayed_departure_15_flights"]
        / carrier_adjusted_delays["operated_flights"]
    )
    carrier_adjusted_delays["observed_to_expected_ratio"] = (
        carrier_adjusted_delays["delayed_departure_15_flights"]
        / carrier_adjusted_delays["expected_delayed_flights"]
    )

    # El rango 1 identifica a la aerolinea con peor desempeno relativo en tasa cruda y ajustada.
    carrier_adjusted_delays["crude_rank"] = (
        carrier_adjusted_delays["delay_rate"]
        .rank(ascending=False, method="min")
        .astype(int)
    )
    carrier_adjusted_delays["adjusted_rank"] = (
        carrier_adjusted_delays["observed_to_expected_ratio"]
        .rank(ascending=False, method="min")
        .astype(int)
    )

    carrier_adjusted_delays = carrier_adjusted_delays.sort_values(
        ["adjusted_rank", "reporting_airline"]
    ).reset_index(drop=True)[
        [
            "reporting_airline",
            "operated_flights",
            "delayed_departure_15_flights",
            "delay_rate",
            "expected_delayed_flights",
            "observed_to_expected_ratio",
            "crude_rank",
            "adjusted_rank",
        ]
    ]

    submission_dir.mkdir(parents=True, exist_ok=True)
    hourly_delay_rates.to_csv(
        submission_dir / "hourly_delay_rates.csv", index=False
    )
    carrier_adjusted_delays.to_csv(
        submission_dir / "carrier_adjusted_delays.csv", index=False
    )

    return hourly_delay_rates, carrier_adjusted_delays
