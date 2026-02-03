# Data Dictionary

This project uses two core tables: a shift-level fact table and a daily KPI fact table. Column types align with `sql/schema.sql`.

**fact_production_shift**
- date (TEXT): Production date in ISO format.
- plant (TEXT): Site name.
- line (TEXT): Production line.
- shift (TEXT): Shift label.
- product (TEXT): Product family.
- planned_minutes (INTEGER): Planned production time in minutes.
- runtime_minutes (INTEGER): Actual runtime minutes.
- downtime_minutes (INTEGER): Unplanned downtime minutes.
- units_produced (INTEGER): Total units produced.
- good_units (INTEGER): Accepted units.
- scrap_units (INTEGER): Rejected units.
- ideal_cycle_time_sec (REAL): Target seconds per unit.
- orders (INTEGER): Orders scheduled.
- orders_on_time (INTEGER): Orders delivered on time.

**fact_kpi_daily**
- date (TEXT): Production date in ISO format.
- plant (TEXT): Site name.
- line (TEXT): Production line.
- planned_minutes (INTEGER): Total planned minutes.
- runtime_minutes (INTEGER): Total runtime minutes.
- downtime_minutes (INTEGER): Total downtime minutes.
- units_produced (INTEGER): Total units produced.
- good_units (INTEGER): Total good units.
- scrap_units (INTEGER): Total scrap units.
- ideal_cycle_time_sec (REAL): Weighted ideal cycle time in seconds.
- orders (INTEGER): Total orders.
- orders_on_time (INTEGER): Orders delivered on time.
- availability (REAL): Runtime over planned time.
- performance (REAL): Ideal cycle vs actual speed.
- quality (REAL): Good units over total units.
- oee (REAL): Availability * Performance * Quality.
- scrap_rate (REAL): Scrap over total units.
- downtime_pct (REAL): Downtime over planned time.
- throughput_per_hour (REAL): Units produced per hour of runtime.
- on_time_delivery (REAL): On-time orders over total orders.
- flag_* (INTEGER): Boolean flags based on target thresholds.

**Data Quality Rules**
- Numeric values must be non-negative.
- `good_units + scrap_units = units_produced`.
- Denominators are safe-divided to avoid zero-division errors.
