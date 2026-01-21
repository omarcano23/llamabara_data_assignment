import os
import json
from datetime import datetime

def create_project_structure():
    """
    Crea la estructura completa de carpetas para el proyecto de análisis
    """
    
    # Definir la estructura
    folders = [
        # Data
        'data/raw',
        'data/processed',
        'data/results',
        
        # Notebooks
        'notebooks',
        
        # Scripts
        'scripts',
        
        # Outputs
        'outputs/figures/exploratory',
        'outputs/figures/sales_summary',
        'outputs/figures/insights',
        'outputs/figures/predictions',
        'outputs/tables',
        'outputs/presentation',
        
        # Reports
        'reports',
        
        # Models
        'models'
    ]
    
    # Crear carpetas
    print("="*80)
    print("CREANDO ESTRUCTURA DE PROYECTO")
    print("="*80)
    print(f"\nFecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    base_path = 'sports_betting_analysis'
    
    for folder in folders:
        full_path = os.path.join(base_path, folder)
        os.makedirs(full_path, exist_ok=True)
        print(f"✓ Creado: {full_path}")
    
    # Crear archivos .gitkeep para carpetas vacías
    for folder in folders:
        gitkeep_path = os.path.join(base_path, folder, '.gitkeep')
        with open(gitkeep_path, 'w') as f:
            f.write('')
    
    print("\n" + "="*80)
    print("CREANDO ARCHIVOS DE CONFIGURACIÓN")
    print("="*80 + "\n")
    
    # Crear README.md
    readme_content = """# Sports Betting Business Analysis

## Descripción del Proyecto
Análisis completo de datos de apuestas deportivas para identificar oportunidades de optimización y crecimiento del negocio.

## Estructura del Proyecto
```
sports_betting_analysis/
├── data/              # Datos raw, procesados y resultados
├── notebooks/         # Jupyter notebooks de análisis
├── scripts/           # Scripts Python modulares
├── outputs/           # Visualizaciones y presentaciones
├── reports/           # Documentación técnica
└── models/            # Modelos predictivos
```

## Requisitos
- Python 3.8+
- Ver requirements.txt para dependencias completas

## Cómo Usar
1. Colocar datos originales en `data/raw/`
2. Ejecutar notebooks en orden numérico
3. Revisar outputs en `outputs/`

## Entregas
1. Sales Summary
2. 5+ Insights del negocio
3. Recomendaciones con análisis cuantitativo
4. Predicciones para Mayo (English Premier League)
5. Presentación ejecutiva

## Autor
[Tu Nombre]

## Fecha
""" + datetime.now().strftime('%Y-%m-%d')
    
    with open(os.path.join(base_path, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(readme_content)
    print("✓ Creado: README.md")
    
    # Crear requirements.txt
    requirements = """# Core Data Analysis
pandas>=2.0.0
numpy>=1.24.0

# Visualization
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0

# Statistical Analysis
scipy>=1.10.0
scikit-learn>=1.2.0
statsmodels>=0.14.0

# Time Series
prophet>=1.1.0

# Jupyter
jupyter>=1.0.0
notebook>=6.5.0

# Utilities
openpyxl>=3.1.0
xlrd>=2.0.1

# Progress bars
tqdm>=4.65.0

# Optional: PowerBI connection
# powerbi-client>=3.0.0
"""
    
    with open(os.path.join(base_path, 'requirements.txt'), 'w') as f:
        f.write(requirements)
    print("✓ Creado: requirements.txt")
    
    # Crear config.py
    config_content = """# Configuration file for the project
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
"""
    
    with open(os.path.join(base_path, 'config.py'), 'w') as f:
        f.write(config_content)
    print("✓ Creado: config.py")
    
    # Crear __init__.py en scripts
    with open(os.path.join(base_path, 'scripts', '__init__.py'), 'w') as f:
        f.write('# Scripts package\n')
    print("✓ Creado: scripts/__init__.py")
    
    # Crear archivo de metadata del proyecto
    metadata = {
        "project_name": "Sports Betting Business Analysis",
        "created_date": datetime.now().strftime('%Y-%m-%d'),
        "version": "1.0.0",
        "description": "Análisis completo de datos de apuestas deportivas",
        "deliverables": [
            "Sales Summary",
            "5+ Business Insights",
            "Quantitative Recommendations",
            "May Predictions (English Premier League)",
            "Executive Presentation"
        ]
    }
    
    with open(os.path.join(base_path, 'project_metadata.json'), 'w') as f:
        json.dump(metadata, f, indent=4)
    print("✓ Creado: project_metadata.json")
    
    print("\n" + "="*80)
    print("✓ ESTRUCTURA CREADA EXITOSAMENTE")
    print("="*80)
    print(f"\nPróximos pasos:")
    print("1. Copiar 'Test_Data.csv' a la carpeta 'data/raw/'")
    print("2. Instalar dependencias: pip install -r requirements.txt")
    print("3. Comenzar con el notebook '01_data_exploration.ipynb'")
    print("="*80)

if __name__ == "__main__":
    create_project_structure()