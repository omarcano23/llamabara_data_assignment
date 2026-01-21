import matplotlib.pyplot as plt
from pathlib import Path


def save_fig(fig, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)


def plot_exploratory_stake_distribution(df, output_path):
    if "Actual_Stake_SGD" not in df.columns:
        raise ValueError("Column Actual_Stake_SGD not found in dataframe")

    fig, ax = plt.subplots(figsize=(10, 5))

    stake = df["Actual_Stake_SGD"]
    p95 = stake.quantile(0.95)

    ax.hist(stake[stake <= p95], bins=50)
    ax.set_title("Distribución de Stake en SGD (hasta P95)")
    ax.set_xlabel("Stake SGD")
    ax.set_ylabel("Frecuencia")

    save_fig(fig, output_path)


def plot_profit_by_group(df, group_col, output_path):
    if "House_Profit_SGD" not in df.columns:
        raise ValueError("Column House_Profit_SGD not found in dataframe")

    if group_col not in df.columns:
        raise ValueError(f"Column {group_col} not found in dataframe")

    grouped = (
        df.groupby(group_col)["House_Profit_SGD"]
          .sum()
          .sort_values()
    )

    fig, ax = plt.subplots(figsize=(12, 6))
    grouped.plot(kind="bar", ax=ax)

    ax.set_title(f"House Profit por {group_col}")
    ax.set_ylabel("Profit SGD")

    save_fig(fig, output_path)
