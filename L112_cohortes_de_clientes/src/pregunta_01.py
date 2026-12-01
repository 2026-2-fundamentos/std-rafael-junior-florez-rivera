from pathlib import Path
import matplotlib

# Se fija el backend no interactivo Agg para renderizar imagenes sin entorno grafico en CI.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


# Genera el mapa de calor de retencion porcentual dejando vacios los periodos no observables.
def _save_retention_heatmap(retention_df, output_path):
    pivot_pct = (
        retention_df.pivot(
            index="cohort_month",
            columns="period_index",
            values="retention_rate",
        )
        * 100.0
    )

    fig, axis = plt.subplots(figsize=(10, 6))
    sns.heatmap(
        pivot_pct,
        annot=True,
        fmt=".1f",
        cmap="Blues",
        cbar_kws={"label": "Retencion (%)"},
        ax=axis,
    )
    axis.set_title("Retencion de clientes por cohorte mensual (%)")
    axis.set_xlabel("Periodo (meses desde la primera compra)")
    axis.set_ylabel("Cohorte de adquisicion")
    fig.tight_layout()
    fig.savefig(output_path, dpi=150)
    # Se cierra la figura explicitamente para liberar memoria al finalizar el renderizado.
    plt.close(fig)


# Construye la tabla de retencion por cohortes mensuales y guarda CSV y heatmap en submission.
def build_cohort_analysis() -> pd.DataFrame:
    input_path = Path("data/sales.csv.gz")
    submission_dir = Path("submission")

    dataframe = pd.read_csv(input_path)
    order_period = pd.to_datetime(dataframe["OrderDate"]).dt.to_period("M")

    # Se asigna a cada cliente el mes de su primera compra como cohorte de adquisicion.
    cohort_period = order_period.groupby(dataframe["CustomerID"]).transform("min")
    dataframe["cohort_month"] = cohort_period.astype(str)
    # Se calcula la diferencia en meses enteros entre cada compra y el mes de adquisicion.
    dataframe["period_index"] = (order_period - cohort_period).apply(
        lambda offset: offset.n
    )

    retention = (
        dataframe.groupby(["cohort_month", "period_index"], as_index=False)[
            "CustomerID"
        ]
        .nunique()
        .rename(columns={"CustomerID": "active_customers"})
        .sort_values(["cohort_month", "period_index"])
        .reset_index(drop=True)
    )

    # El tamano inicial de cada cohorte corresponde a los clientes activos en el periodo 0.
    cohort_sizes = retention.loc[
        retention["period_index"] == 0, ["cohort_month", "active_customers"]
    ].rename(columns={"active_customers": "cohort_size"})

    retention = retention.merge(cohort_sizes, on="cohort_month", how="left")
    retention["retention_rate"] = (
        retention["active_customers"] / retention["cohort_size"]
    )
    retention = retention[
        [
            "cohort_month",
            "period_index",
            "active_customers",
            "cohort_size",
            "retention_rate",
        ]
    ]

    submission_dir.mkdir(parents=True, exist_ok=True)
    retention.to_csv(submission_dir / "cohort_retention.csv", index=False)
    _save_retention_heatmap(
        retention, submission_dir / "cohort_retention_heatmap.png"
    )

    return retention
