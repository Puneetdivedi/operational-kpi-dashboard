from __future__ import annotations

from typing import Iterable

import pandas as pd

from opsdash import metrics

BASE_COLUMNS = [
    'date',
    'plant',
    'line',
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


def _safe_div_series(numer: pd.Series, denom: pd.Series) -> pd.Series:
    return (numer / denom.replace(0, pd.NA)).fillna(0)


def add_kpis(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out['availability'] = _safe_div_series(out['runtime_minutes'], out['planned_minutes'])
    out['performance'] = _safe_div_series(
        out['ideal_cycle_time_sec'] * out['units_produced'],
        out['runtime_minutes'] * 60,
    )
    out['performance'] = out['performance'].clip(upper=1.2)
    out['quality'] = _safe_div_series(out['good_units'], out['units_produced'])
    out['oee'] = out['availability'] * out['performance'] * out['quality']
    out['scrap_rate'] = _safe_div_series(out['scrap_units'], out['units_produced'])
    out['downtime_pct'] = _safe_div_series(out['downtime_minutes'], out['planned_minutes'])
    out['throughput_per_hour'] = _safe_div_series(
        out['units_produced'],
        out['runtime_minutes'] / 60,
    )
    out['on_time_delivery'] = _safe_div_series(out['orders_on_time'], out['orders'])
    return out


def add_flags(df: pd.DataFrame, targets: dict) -> pd.DataFrame:
    if not targets:
        return df
    out = df.copy()

    def apply_flag(metric: str, higher_is_better: bool = True) -> None:
        target = targets.get(metric)
        if target is None:
            return
        if higher_is_better:
            out[f'flag_{metric}'] = out[metric] < target
        else:
            out[f'flag_{metric}'] = out[metric] > target

    apply_flag('oee', True)
    apply_flag('availability', True)
    apply_flag('performance', True)
    apply_flag('quality', True)
    apply_flag('scrap_rate', False)
    apply_flag('downtime_pct', False)
    apply_flag('on_time_delivery', True)
    return out


def _weighted_cycle_time(df: pd.DataFrame, group_cols: Iterable[str]) -> pd.DataFrame:
    weighted = df.copy()
    weighted['weighted_cycle'] = weighted['ideal_cycle_time_sec'] * weighted['units_produced']
    weighted_sum = weighted.groupby(list(group_cols), as_index=False)['weighted_cycle'].sum()
    return weighted_sum


def rollup(df: pd.DataFrame, group_cols: list[str], targets: dict | None = None) -> pd.DataFrame:
    working = df.copy()
    working['date'] = pd.to_datetime(working['date'])

    agg = working.groupby(group_cols, as_index=False).agg(
        {
            'planned_minutes': 'sum',
            'runtime_minutes': 'sum',
            'downtime_minutes': 'sum',
            'units_produced': 'sum',
            'good_units': 'sum',
            'scrap_units': 'sum',
            'orders': 'sum',
            'orders_on_time': 'sum',
        }
    )

    weighted = _weighted_cycle_time(working, group_cols)
    agg = agg.merge(weighted, on=group_cols, how='left')
    agg['ideal_cycle_time_sec'] = _safe_div_series(agg['weighted_cycle'], agg['units_produced'])
    agg.drop(columns=['weighted_cycle'], inplace=True)

    agg = add_kpis(agg)
    if targets:
        agg = add_flags(agg, targets)
    return agg


def aggregate_daily(raw_df: pd.DataFrame, targets: dict | None = None) -> pd.DataFrame:
    return rollup(raw_df, ['date', 'plant', 'line'], targets)


def summarize_kpis(df: pd.DataFrame) -> dict:
    totals = {
        'planned_minutes': df['planned_minutes'].sum(),
        'runtime_minutes': df['runtime_minutes'].sum(),
        'downtime_minutes': df['downtime_minutes'].sum(),
        'units_produced': df['units_produced'].sum(),
        'good_units': df['good_units'].sum(),
        'scrap_units': df['scrap_units'].sum(),
        'orders': df['orders'].sum(),
        'orders_on_time': df['orders_on_time'].sum(),
    }
    weighted_cycle = (df['ideal_cycle_time_sec'] * df['units_produced']).sum()
    ideal_cycle = metrics.safe_div(weighted_cycle, totals['units_produced'])

    availability = metrics.safe_div(totals['runtime_minutes'], totals['planned_minutes'])
    performance = metrics.safe_div(ideal_cycle * totals['units_produced'], totals['runtime_minutes'] * 60)
    performance = min(performance, 1.2)
    quality = metrics.safe_div(totals['good_units'], totals['units_produced'])
    oee = availability * performance * quality
    scrap_rate = metrics.safe_div(totals['scrap_units'], totals['units_produced'])
    downtime_pct = metrics.safe_div(totals['downtime_minutes'], totals['planned_minutes'])
    throughput_per_hour = metrics.safe_div(totals['units_produced'], totals['runtime_minutes'] / 60)
    on_time_delivery = metrics.safe_div(totals['orders_on_time'], totals['orders'])

    return {
        'availability': availability,
        'performance': performance,
        'quality': quality,
        'oee': oee,
        'scrap_rate': scrap_rate,
        'downtime_pct': downtime_pct,
        'throughput_per_hour': throughput_per_hour,
        'on_time_delivery': on_time_delivery,
    }
