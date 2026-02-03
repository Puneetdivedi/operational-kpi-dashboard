from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

from opsdash.config import PROJECT_ROOT

DEFAULT_DB_PATH = PROJECT_ROOT / 'data' / 'warehouse' / 'ops_kpi.db'


def write_to_sqlite(
    raw_df: pd.DataFrame,
    daily_df: pd.DataFrame,
    db_path: Path | None = None,
) -> Path:
    path = Path(db_path) if db_path else DEFAULT_DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(path) as conn:
        raw_df.to_sql('fact_production_shift', conn, if_exists='replace', index=False)
        daily_df.to_sql('fact_kpi_daily', conn, if_exists='replace', index=False)
    return path
