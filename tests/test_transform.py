from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'src'))

from opsdash.transform import aggregate_daily  # noqa: E402


def test_aggregate_daily():
    df = pd.DataFrame(
        [
            {
                'date': '2026-01-01',
                'plant': 'Plant A',
                'line': 'Line 1',
                'shift': 'A',
                'product': 'Widget-A',
                'planned_minutes': 100,
                'runtime_minutes': 80,
                'downtime_minutes': 20,
                'units_produced': 100,
                'good_units': 95,
                'scrap_units': 5,
                'ideal_cycle_time_sec': 30,
                'orders': 10,
                'orders_on_time': 9,
            },
            {
                'date': '2026-01-01',
                'plant': 'Plant A',
                'line': 'Line 1',
                'shift': 'B',
                'product': 'Widget-A',
                'planned_minutes': 100,
                'runtime_minutes': 90,
                'downtime_minutes': 10,
                'units_produced': 120,
                'good_units': 118,
                'scrap_units': 2,
                'ideal_cycle_time_sec': 30,
                'orders': 12,
                'orders_on_time': 11,
            },
        ]
    )

    daily = aggregate_daily(df)
    assert len(daily) == 1
    row = daily.iloc[0]
    assert row['planned_minutes'] == 200
    assert row['runtime_minutes'] == 170
    assert row['units_produced'] == 220
    assert round(row['availability'], 3) == 0.85
    assert round(row['quality'], 3) == 0.968
