from __future__ import annotations

REQUIRED_COLUMNS = {
    'date',
    'plant',
    'line',
    'shift',
    'product',
    'planned_minutes',
    'runtime_minutes',
    'downtime_minutes',
    'units_produced',
    'good_units',
    'scrap_units',
    'ideal_cycle_time_sec',
    'orders',
    'orders_on_time',
}

NUMERIC_COLUMNS = [
    'planned_minutes',
    'runtime_minutes',
    'downtime_minutes',
    'units_produced',
    'good_units',
    'scrap_units',
    'ideal_cycle_time_sec',
    'orders',
    'orders_on_time',
]


def validate_raw(df) -> None:
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f'Missing columns: {sorted(missing)}')

    if (df[NUMERIC_COLUMNS] < 0).any().any():
        raise ValueError('Negative values found in numeric columns')

    if (df['good_units'] + df['scrap_units'] != df['units_produced']).any():
        raise ValueError('Good units + scrap units must equal units produced')
