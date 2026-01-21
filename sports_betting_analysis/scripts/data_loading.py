import pandas as pd
from pathlib import Path

def load_raw_data(project_root):
    """
    Carga el dataset original desde data/raw
    """
    data_path = Path(project_root) / "data" / "raw" / "Test Data.csv"
    
    if not data_path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {data_path}")
    
    df = pd.read_csv(data_path)
    return df


def load_clean_data(project_root, dataset="financial"):
    """
    Carga los datos limpios desde data/processed

    dataset:
        - "financial" -> bets_clean_financial.csv
        - "modeling"  -> bets_clean_modeling.csv
    """
    if dataset == "financial":
        path = Path(project_root) / "data" / "processed" / "bets_clean_financial.csv"
    elif dataset == "modeling":
        path = Path(project_root) / "data" / "processed" / "bets_clean_modeling.csv"
    else:
        raise ValueError("dataset debe ser 'financial' o 'modeling'")

    if not path.exists():
        raise FileNotFoundError(f"No se encontró el archivo: {path}")

    return pd.read_csv(path, parse_dates=["TransDate", "Winlostdate"])
