from collections import Counter
import csv
import gzip
import json
from pathlib import Path
import re


# Normaliza un encabezado removiendo BOM, espacios extremos y espacios internos por guion bajo.
def _normalize_header(raw_header):
    cleaned = raw_header.lstrip("\ufeff").strip().lower()
    return re.sub(r"\s+", "_", cleaned)


# Determina si una celda debe contabilizarse como valor faltante segun las reglas del diagnostico.
def _is_missing(value):
    stripped = value.strip()
    return stripped == "" or stripped == "N/A"


# Verifica si un valor numerico no faltante de unidades deja de ser un entero positivo valido.
def _is_invalid_unit(value):
    if _is_missing(value):
        return False

    try:
        numeric_value = float(value.strip())
    except ValueError:
        # Los textos no numericos se excluyen porque la metrica evalua valores numericos invalidos.
        return False

    return numeric_value <= 0 or not numeric_value.is_integer()


# Construye y guarda el reporte de calidad de data/ventas.csv.gz sin modificar los datos crudos.
def main():
    data_path = Path("data/ventas.csv.gz")
    submission_path = Path("submission/data_quality_report.json")

    required_columns = [
        "supplier_id",
        "supplier",
        "country",
        "city",
        "purchase_date",
        "amount",
        "discount",
        "weight",
        "units",
        "unit_price",
        "contact_email",
    ]
    email_pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    # Se usa csv.reader sobre gzip para conservar cada celda exacta sin conversiones implicitas de Pandas.
    with gzip.open(data_path, mode="rt", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        raw_headers = next(reader)
        rows = list(reader)

    headers = [_normalize_header(header) for header in raw_headers]
    header_set = set(headers)
    required_set = set(required_columns)

    # Se compara contra un conjunto de tuplas para contar filas identicas repetidas.
    seen_rows = set()
    duplicate_row_count = 0
    for row in rows:
        row_key = tuple(row)
        if row_key in seen_rows:
            duplicate_row_count += 1
        else:
            seen_rows.add(row_key)

    # Se cuentan todas las filas cuyo supplier_id aparece mas de una vez, no solo las excedentes.
    supplier_id_idx = headers.index("supplier_id")
    supplier_counts = Counter(row[supplier_id_idx] for row in rows)
    duplicate_supplier_id_row_count = sum(
        count for count in supplier_counts.values() if count > 1
    )

    missing_value_count_by_column = {
        column: sum(1 for row in rows if _is_missing(row[col_idx]))
        for col_idx, column in enumerate(headers)
    }

    email_idx = headers.index("contact_email")
    invalid_email_count = sum(
        1 for row in rows if not email_pattern.match(row[email_idx].strip())
    )

    units_idx = headers.index("units")
    invalid_unit_count = sum(
        1 for row in rows if _is_invalid_unit(row[units_idx])
    )

    # Se preservan los textos exactos de country para evidenciar problemas de estandarizacion.
    country_idx = headers.index("country")
    country_values = sorted({row[country_idx] for row in rows})

    report = {
        "row_count": len(rows),
        "column_count": len(headers),
        "missing_required_columns": sorted(required_set - header_set),
        "unexpected_columns": sorted(header_set - required_set),
        "duplicate_row_count": duplicate_row_count,
        "duplicate_supplier_id_row_count": duplicate_supplier_id_row_count,
        "missing_value_count_by_column": missing_value_count_by_column,
        "invalid_email_count": invalid_email_count,
        "invalid_unit_count": invalid_unit_count,
        "country_values": country_values,
    }

    submission_path.parent.mkdir(parents=True, exist_ok=True)
    submission_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return report
