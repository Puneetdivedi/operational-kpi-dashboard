from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'src'))

from opsdash import config, io, transform  # noqa: E402


def main() -> None:
    raw = io.load_raw()
    daily = transform.aggregate_daily(raw, config.load_targets())
    summary = transform.summarize_kpis(daily)

    print('KPI summary')
    for key, value in summary.items():
        print(f'{key}: {value:.4f}')


if __name__ == '__main__':
    main()
