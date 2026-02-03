from __future__ import annotations


def safe_div(numerator: float, denominator: float) -> float:
    if denominator == 0:
        return 0.0
    return float(numerator) / float(denominator)


def availability(runtime_min: float, planned_min: float) -> float:
    return safe_div(runtime_min, planned_min)


def performance(ideal_cycle_sec: float, units: float, runtime_min: float) -> float:
    raw = safe_div(ideal_cycle_sec * units, runtime_min * 60)
    return min(raw, 1.2)


def quality(good_units: float, units: float) -> float:
    return safe_div(good_units, units)


def oee(availability_val: float, performance_val: float, quality_val: float) -> float:
    return availability_val * performance_val * quality_val


def scrap_rate(scrap_units: float, units: float) -> float:
    return safe_div(scrap_units, units)


def downtime_pct(downtime_min: float, planned_min: float) -> float:
    return safe_div(downtime_min, planned_min)


def throughput_per_hour(units: float, runtime_min: float) -> float:
    return safe_div(units, runtime_min / 60)
