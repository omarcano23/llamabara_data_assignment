def add_time_features(df):
    df = df.copy()

    df["Year"] = df["TransDate"].dt.year
    df["Month"] = df["TransDate"].dt.month
    df["Month_Name"] = df["TransDate"].dt.month_name()
    df["Day"] = df["TransDate"].dt.day
    df["DayOfWeek"] = df["TransDate"].dt.dayofweek
    df["Hour"] = df["TransDate"].dt.hour

    return df


def add_business_metrics(df):
    df = df.copy()

    df["Stake_x_Odds"] = df["Actual_Stake"] * df["Odds"]

    return df


def add_business_dimensions(df):
    """
    Agrega columnas semánticas de negocio:
    - League_Name
    - Website_Name
    """
    df = df.copy()

    league_map = {
        3: "English Premier League",
        4: "Italy Serie A",
        5: "Germany Bundesliga",
        6: "Spain La Liga",
        13: "Uefa Champions League",
        86: "English Championship",
        136: "Mexico Primera Division",
        187: "NBA",
        48952: "Copa Libertadores",
        56025: "Peru Liga 1",
        57605: "Indonesia Liga 1"
    }

    web_map = {
        "Web_001": "BetNova",
        "Web_002": "WagerZone",
        "Web_003": "InkaMaxWin",
        "Web_004": "ColossalWin",
        "Web_005": "ChasquiPlay",
        "Web_006": "FastStake",
        "Web_007": "CuscoOdds",
        "Web_008": "SureStrike",
        "Web_009": "PachaWin",
        "Web_010": "InfinityWin"
    }

    df["League_Name"] = df["LeagueId"].map(league_map).fillna("Other")
    df["Website_Name"] = df["WebId"].map(web_map).fillna("Other")

    return df
