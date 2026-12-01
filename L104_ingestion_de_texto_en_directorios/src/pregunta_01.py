from pathlib import Path
import pandas as pd


# Construye un DataFrame ordenado leyendo los archivos de texto de cada subcarpeta de sentimiento.
def _build_split_dataframe(split_dir):
    rows = []

    # Se ordenan carpetas y archivos alfabeticamente para garantizar reproducibilidad del dataset.
    for target_dir in sorted(path for path in split_dir.iterdir() if path.is_dir()):
        target = target_dir.name
        for text_file in sorted(target_dir.glob("*.txt")):
            # Solo se eliminan espacios extremos para preservar intacto el contenido original.
            phrase = text_file.read_text(encoding="utf-8").strip()
            rows.append({"phrase": phrase, "target": target})

    return pd.DataFrame(rows, columns=["phrase", "target"])


# Genera los archivos train_dataset.csv y test_dataset.csv en la carpeta submission.
def pregunta_01():
    data_dir = Path("data")
    submission_dir = Path("submission")
    # Se asegura la existencia del directorio de salida antes de escribir los CSV.
    submission_dir.mkdir(parents=True, exist_ok=True)

    for split in ("train", "test"):
        dataframe = _build_split_dataframe(data_dir / split)
        output_path = submission_dir / f"{split}_dataset.csv"
        dataframe.to_csv(output_path, index=False)
