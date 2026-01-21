# Configuration file for the project
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent
DATA_RAW = PROJECT_ROOT / 'data' / 'raw'
DATA_PROCESSED = PROJECT_ROOT / 'data' / 'processed'
DATA_RESULTS = PROJECT_ROOT / 'data' / 'results'
OUTPUTS_FIGURES = PROJECT_ROOT / 'outputs' / 'figures'
OUTPUTS_TABLES = PROJECT_ROOT / 'outputs' / 'tables'
MODELS = PROJECT_ROOT / 'models'

# Data files
RAW_DATA_FILE = 'Test_Data.csv'
CLEAN_DATA_FILE = 'data_cleaned_valid_bets.csv'

# Analysis parameters
RANDOM_STATE = 42
TEST_SIZE = 0.2

# Currency conversion (if needed)
TARGET_CURRENCY = 'SGD'

# League IDs
LEAGUE_MAPPING = {
    3: 'English Premier League',
    4: 'Italy Serie A',
    5: 'Germany Bundesliga',
    6: 'Spain La Liga',
    13: 'UEFA Champions League',
    86: 'English Championship',
    136: 'Mexico Primera Division',
    187: 'NBA',
    48952: 'Copa Libertadores',
    56025: 'Peru Liga 1',
    57605: 'Indonesia Liga 1'
}

# Website mapping
WEBSITE_MAPPING = {
    'Web_001': 'BetNova',
    'Web_002': 'WagerZone',
    'Web_003': 'InkaMaxWin',
    'Web_004': 'ColossalWin',
    'Web_005': 'ChasquiPlay',
    'Web_006': 'FastStake',
    'Web_007': 'CuscoOdds',
    'Web_008': 'SureStrike',
    'Web_009': 'PachaWin',
    'Web_010': 'InfinityWin'
}

# Visualization settings
FIGURE_SIZE = (12, 6)
DPI = 300
STYLE = 'seaborn-v0_8-darkgrid'
