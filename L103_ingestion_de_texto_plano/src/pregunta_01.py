from pathlib import Path
import re
import pandas as pd


# Normaliza las palabras clave acumuladas colapsando espacios y removiendo el punto final.
def _clean_keywords(parts):
    joined = " ".join(parts)
    # Se colapsan multiples espacios heredados de la alineacion de ancho fijo del reporte.
    collapsed = re.sub(r"\s+", " ", joined).strip().rstrip(".")
    # Se estandariza la separacion despues de cada coma a una coma y un unico espacio.
    return re.sub(r"\s*,\s*", ", ", collapsed)


# Parsea data/clusters_report.txt y devuelve un DataFrame estructurado con los 13 clusters.
def pregunta_01():
    report_path = Path("data/clusters_report.txt")
    # Patron para detectar la linea inicial de cada cluster con numero, cantidad, porcentaje y texto.
    cluster_pattern = re.compile(r"^\s*(\d+)\s+(\d+)\s+([\d,]+)\s*%\s*(.*)$")

    rows = []
    current = None
    keyword_parts = []

    with report_path.open(mode="r", encoding="utf-8") as file:
        # Se omiten las primeras cuatro lineas porque corresponden al encabezado y al separador.
        lines = file.readlines()[4:]

    for raw_line in lines:
        line = raw_line.strip()
        # Las lineas vacias separan bloques de clusters y no aportan contenido.
        if not line:
            continue

        match = cluster_pattern.match(raw_line)
        if match:
            # Si ya habia un cluster abierto, se consolida antes de iniciar el siguiente.
            if current is not None:
                current["principales_palabras_clave"] = _clean_keywords(keyword_parts)
                rows.append(current)

            current = {
                "cluster": int(match.group(1)),
                "cantidad_de_palabras_clave": int(match.group(2)),
                # Se reemplaza la coma decimal europea por punto para convertir a flotante.
                "porcentaje_de_palabras_clave": float(match.group(3).replace(",", ".")),
            }
            keyword_parts = [match.group(4).strip()]
        elif current is not None:
            # Las lineas sin encabezado numerico son continuaciones de las palabras clave actuales.
            keyword_parts.append(line)

    # Se agrega el ultimo cluster pendiente al terminar de recorrer el archivo.
    if current is not None:
        current["principales_palabras_clave"] = _clean_keywords(keyword_parts)
        rows.append(current)

    return pd.DataFrame(rows)
