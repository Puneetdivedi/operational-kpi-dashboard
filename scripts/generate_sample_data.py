from __future__ import annotations

from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'src'))

from opsdash.config import PROJECT_ROOT  # noqa: E402


def main() -> None:
    rng = np.random.default_rng(7)
    dates = pd.date_range('2026-01-01', periods=60, freq='D')
    plants = ['Plant A', 'Plant B']
    lines = ['Line 1', 'Line 2']

    rows = []
    for date in dates:
        for plant in plants:
            for line in lines:
                planned = 480
                runtime = int(rng.integers(380, 461))
                downtime = planned - runtime
                units = int(rng.integers(700, 901))
                scrap = int(rng.integers(10, 41))
                good = units - scrap
                ideal = int(rng.choice([27, 28, 30, 31]))
                orders = int(rng.integers(40, 56))
                on_time = max(0, orders - int(rng.integers(0, 6)))
                shift = 'A' if line == 'Line 1' else 'B'
                product = 'Widget-A' if plant == 'Plant A' else 'Widget-B'

                rows.append(
                    {
                        'date': date.date().isoformat(),
                        'plant': plant,
                        'line': line,
                        'shift': shift,
                        'product': product,
                        'planned_minutes': planned,
                        'runtime_minutes': runtime,
                        'downtime_minutes': downtime,
                        'units_produced': units,
                        'good_units': good,
                        'scrap_units': scrap,
                        'ideal_cycle_time_sec': ideal,
                        'orders': orders,
                        'orders_on_time': on_time,
                    }
                )

    df = pd.DataFrame(rows)
    output_path = PROJECT_ROOT / 'data' / 'raw' / 'sample_production.csv'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f'Wrote {output_path}')


if __name__ == '__main__':
    main()
