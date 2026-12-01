from pathlib import Path
import pandas as pd


# Construye las tres tablas de rentabilidad, bandas de descuento y segmentos prioritarios.
def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    input_path = Path("data/superstore_orders.csv.gz")
    submission_dir = Path("submission")

    # El archivo usa punto y coma como delimitador y coma como separador decimal europeo.
    dataframe = pd.read_csv(input_path, sep=";", decimal=",")

    # Se calculan indicadores auxiliares una sola vez para reutilizarlos en las tres agregaciones.
    dataframe["is_loss"] = dataframe["Profit"] < 0
    dataframe["loss_amount"] = (-dataframe["Profit"]).clip(lower=0)

    total_lines = int(len(dataframe))
    total_orders = int(dataframe["Order ID"].nunique())
    total_sales = float(dataframe["Sales"].sum())
    total_profit = float(dataframe["Profit"].sum())
    total_loss_lines = int(dataframe["is_loss"].sum())
    total_lost_profit = float(dataframe["loss_amount"].sum())

    summary = pd.DataFrame(
        [
            {
                "lines": total_lines,
                "orders": total_orders,
                "sales": total_sales,
                "profit": total_profit,
                "profit_margin": total_profit / total_sales,
                "loss_lines": total_loss_lines,
                "loss_line_rate": total_loss_lines / total_lines,
                "lost_profit": total_lost_profit,
            }
        ]
    )

    # Se discretiza el descuento en categorias ordenadas para preservar el orden de negocio.
    band_labels = ["0%", "1%-5%", "6%-10%", "más de 10%"]
    dataframe["discount_band"] = pd.cut(
        dataframe["Discount"],
        bins=[-1e-9, 0.0, 0.05, 0.10, float("inf")],
        labels=band_labels,
        right=True,
    )

    discount_summary = (
        dataframe.groupby("discount_band", observed=False)
        .agg(
            lines=("Order ID", "size"),
            sales=("Sales", "sum"),
            profit=("Profit", "sum"),
            loss_line_rate=("is_loss", "mean"),
            lost_profit=("loss_amount", "sum"),
        )
        .reset_index()
    )
    discount_summary["profit_margin"] = (
        discount_summary["profit"] / discount_summary["sales"]
    )
    discount_summary = discount_summary[
        [
            "discount_band",
            "lines",
            "sales",
            "profit",
            "profit_margin",
            "loss_line_rate",
            "lost_profit",
        ]
    ]

    segments = (
        dataframe.groupby(["Customer Segment", "Product Category"], as_index=False)
        .agg(
            lines=("Order ID", "size"),
            sales=("Sales", "sum"),
            profit=("Profit", "sum"),
            lost_profit=("loss_amount", "sum"),
        )
    )
    segments["profit_margin"] = segments["profit"] / segments["sales"]

    # Se filtran segmentos con volumen representativo y se priorizan por mayor perdida acumulada.
    priority_segments = (
        segments.loc[segments["lines"] >= 100]
        .sort_values("lost_profit", ascending=False)
        .head(5)
        .reset_index(drop=True)[
            [
                "Customer Segment",
                "Product Category",
                "lines",
                "sales",
                "profit",
                "profit_margin",
                "lost_profit",
            ]
        ]
    )

    submission_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(submission_dir / "profitability_summary.csv", index=False)
    discount_summary.to_csv(submission_dir / "discount_summary.csv", index=False)
    priority_segments.to_csv(
        submission_dir / "priority_segments.csv", index=False
    )

    return summary, discount_summary, priority_segments
