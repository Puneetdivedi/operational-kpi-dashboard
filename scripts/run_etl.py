from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / 'src'))

from opsdash import config, db, io, transform, validation  # noqa: E402


def main() -> None:
    raw = io.load_raw()
    validation.validate_raw(raw)

    targets = config.load_targets()
    daily = transform.aggregate_daily(raw, targets)

    processed_path = io.save_processed(daily)
    db_path = db.write_to_sqlite(raw, daily)

    print(f'Wrote {processed_path}')
    print(f'Wrote {db_path}')


if __name__ == '__main__':
    main()
