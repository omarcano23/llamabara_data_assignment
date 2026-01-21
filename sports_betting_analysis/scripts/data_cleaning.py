import pandas as pd
from pathlib import Path

VALID_STATUSES = ["WON", "LOSE", "DRAW"]

def validate_schema(df):
    """
    Verifica columnas obligatorias
    """
    required_cols = [
        "TransId", "TransDate", "Actual_Stake", "Winlost",
        "ActualRate", "Status", "CurrencyStr"
    ]
    
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Faltan columnas obligatorias: {missing}")


def clean_data(df):
    """
    Limpieza general del dataset
    """
    df = df.copy()

    # Fechas
    df["TransDate"] = pd.to_datetime(df["TransDate"], errors="coerce")
    df["Winlostdate"] = pd.to_datetime(df["Winlostdate"], errors="coerce")

    # Eliminar duplicados por TransId
    df = df.drop_duplicates(subset=["TransId"])

    # Normalizar Status
    df["Status"] = df["Status"].str.upper().str.strip()

    # Marcar apuestas válidas
    df["Is_Valid_Bet"] = df["Status"].isin(VALID_STATUSES)

    return df

def apply_business_rules(df, rules):
    df = df.copy()

    if rules["remove_zero_or_negative_stake"]:
        df = df[df["Actual_Stake"] > 0]

    df = df[df["Status"].isin(rules["valid_statuses"])]

    if "MaxBet" in df.columns and rules["remove_maxbet_violations"]:
        df = df[df["Actual_Stake"] <= df["MaxBet"]]

    return df

def filter_valid_bets(df):
    """
    Devuelve solo apuestas válidas
    """
    return df[df["Is_Valid_Bet"]].copy()


def add_sgd_columns(df):
    """
    Convierte a SGD y calcula profit correcto de la casa
    """
    df = df.copy()

    # Valores en SGD
    df["Actual_Stake_SGD"] = df["Actual_Stake"] * df["ActualRate"]
    df["Winlost_SGD"] = df["Winlost"] * df["ActualRate"]

    # Profit correcto de la casa:
    # Lo que recibe (stake) menos lo que paga (winlost)
    df["House_Profit_SGD"] = (df["Actual_Stake"] - df["Winlost"]) * df["ActualRate"]

    return df


def generate_data_quality_report(df, output_path):
    """
    Genera reporte de calidad de datos
    """
    lines = []

    lines.append("# Data Quality Report\n")
    lines.append(f"Total registros: {len(df):,}\n")
    lines.append(f"Columnas: {len(df.columns)}\n\n")

    lines.append("## Valores nulos\n")
    nulls = df.isnull().sum()
    lines.append(nulls.to_string())
    lines.append("\n\n")

    lines.append("## Status distribution\n")
    lines.append(df["Status"].value_counts().to_string())
    lines.append("\n\n")

    lines.append("## Duplicados por TransId\n")
    lines.append(str(df["TransId"].duplicated().sum()))

    output_path = Path(output_path)
    output_path.write_text("\n".join(lines), encoding="utf-8")
