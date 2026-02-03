# Data Directory

This folder holds raw inputs, processed aggregates, and the SQLite warehouse produced by the ETL.

**Raw Data**
- Location: `data/raw/sample_production.csv`
- Grain: one row per date, plant, line, and shift.
- Required columns: `date`, `plant`, `line`, `shift`, `product`, `planned_minutes`, `runtime_minutes`,
  `downtime_minutes`, `units_produced`, `good_units`, `scrap_units`, `ideal_cycle_time_sec`, `orders`,
  `orders_on_time`.
- Validation rules enforced by `src/opsdash/validation.py`:
  - Numeric columns must be non-negative.
  - `good_units + scrap_units = units_produced`.

**Processed Data**
- Location: `data/processed/kpi_daily.csv`
- Grain: one row per date, plant, and line.
- Includes KPI fields, derived rates, and optional flags based on targets.

**Warehouse**
- Location: `data/warehouse/ops_kpi.db`
- Tables: `fact_production_shift`, `fact_kpi_daily`
- SQL schema and views are in `sql/schema.sql` and `sql/views.sql`.

**Refresh**
- Generate sample data: `python scripts/generate_sample_data.py`
- Run ETL and build warehouse: `python scripts/run_etl.py`
