import json
from pathlib import Path
import pandas as pd


# Evalua un esquema de cuasi-identificadores bajo k-anonimato y diversidad del atributo smoker.
def _evaluate_scheme(dataframe, quasi_identifiers, min_k):
    group_sizes = dataframe.groupby(quasi_identifiers, observed=True).size()
    # Se usa transform para filtrar filas en su orden original sin reindexar el DataFrame.
    row_group_sizes = dataframe.groupby(
        quasi_identifiers, observed=True
    )["smoker"].transform("size")
    published = dataframe.loc[row_group_sizes >= min_k].copy()

    published_grouped = published.groupby(quasi_identifiers, observed=True)
    published_sizes = published_grouped.size()
    smoker_diversity = published_grouped["smoker"].nunique()
    # Una clase publicada carece de diversidad si todos sus registros comparten el mismo valor de smoker.
    non_diverse_index = smoker_diversity[smoker_diversity == 1].index

    metrics = {
        "quasi_identifiers": quasi_identifiers,
        "equivalence_classes": int(len(group_sizes)),
        "k_before_suppression": int(group_sizes.min()),
        "suppressed_records": int(len(dataframe) - len(published)),
        "published_records": int(len(published)),
        "published_classes": int(len(published_sizes)),
        "classes_without_smoker_diversity": int(len(non_diverse_index)),
        "records_without_smoker_diversity": int(
            published_sizes.loc[non_diverse_index].sum()
        ),
    }

    return metrics, published


# Mide riesgo de reidentificacion, selecciona el mejor esquema k=5 y guarda reporte y tabla publicada.
def pregunta_01():
    input_path = Path("data/insurance.csv.gz")
    submission_dir = Path("submission")
    min_k = 5

    dataframe = pd.read_csv(input_path)

    # Se evalua el riesgo inicial sobre los cinco cuasi-identificadores sin generalizar.
    original_qis = ["age", "sex", "bmi", "children", "region"]
    original_sizes = dataframe.groupby(original_qis, observed=True).size()
    original_k = int(original_sizes.min())
    original_unique_records = int((original_sizes == 1).sum())

    # Se discretizan variables continuas y discretas en rangos para formar clases de equivalencia.
    dataframe["age_group"] = pd.cut(
        dataframe["age"],
        bins=[18, 30, 40, 50, 65],
        labels=["18-29", "30-39", "40-49", "50-64"],
        right=False,
    ).astype(str)
    dataframe["bmi_group"] = pd.cut(
        dataframe["bmi"],
        bins=[-float("inf"), 18.5, 25.0, 30.0, float("inf")],
        labels=["bajo peso", "normal", "sobrepeso", "obesidad"],
        right=False,
    ).astype(str)
    dataframe["children_group"] = pd.cut(
        dataframe["children"],
        bins=[-1, 0, 2, float("inf")],
        labels=["0", "1-2", "3+"],
        right=True,
    ).astype(str)

    scheme_definitions = {
        "with_children": [
            "age_group",
            "sex",
            "bmi_group",
            "children_group",
            "region",
        ],
        "without_children": [
            "age_group",
            "sex",
            "bmi_group",
            "region",
        ],
    }

    schemes = {}
    published_tables = {}
    for scheme_name, quasi_identifiers in scheme_definitions.items():
        metrics, published = _evaluate_scheme(
            dataframe, quasi_identifiers, min_k
        )
        schemes[scheme_name] = metrics
        published_tables[scheme_name] = published

    # Se selecciona el esquema que conserva mas registros publicados cumpliendo k >= 5.
    selected_scheme = max(
        schemes, key=lambda name: schemes[name]["published_records"]
    )
    selected_qis = scheme_definitions[selected_scheme]
    selected_published = published_tables[selected_scheme][
        selected_qis + ["smoker", "charges"]
    ]

    report = {
        "original_k": original_k,
        "original_unique_records": original_unique_records,
        "schemes": schemes,
        "selected_scheme": selected_scheme,
        "mean_charges_original": float(dataframe["charges"].mean()),
        "mean_charges_published": float(selected_published["charges"].mean()),
        "smoker_rate_original": float((dataframe["smoker"] == "yes").mean()),
        "smoker_rate_published": float(
            (selected_published["smoker"] == "yes").mean()
        ),
    }

    submission_dir.mkdir(parents=True, exist_ok=True)
    selected_published.to_csv(
        submission_dir / "insurance_published.csv", index=False
    )
    (submission_dir / "privacy_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return report
