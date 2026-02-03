from __future__ import annotations

from pathlib import Path

import pandas as pd

from opsdash.config import PROJECT_ROOT

RAW_PATH = PROJECT_ROOT / 'data' / 'raw' / 'sample_production.csv'
PROCESSED_PATH = PROJECT_ROOT / 'data' / 'processed' / 'kpi_daily.csv'


def load_raw(path: Path | None = None) -> pd.DataFrame:
    data_path = Path(path) if path else RAW_PATH
    return pd.read_csv(data_path, parse_dates=['date'])


def save_processed(df: pd.DataFrame, path: Path | None = None) -> Path:
    data_path = Path(path) if path else PROCESSED_PATH
    data_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(data_path, index=False)
    return data_path
