# Architecture

The pipeline is designed to be deterministic, auditable, and BI-friendly. It keeps KPI calculations in a single source of truth while providing both a Streamlit UI and a SQL warehouse for BI tools.

**High-Level Flow**
```
data/raw/*.csv
  -> validation (opsdash.validation)
  -> KPI transforms (opsdash.transform)
  -> data/processed/kpi_daily.csv
  -> data/warehouse/ops_kpi.db
  -> Streamlit dashboard and Power BI
```

**Layers**
- Ingestion: raw shift-level CSVs in `data/raw/`.
- Validation: checks for missing columns, negative values, and unit totals.
- Transform: KPI calculations and daily rollups.
- Serving: SQLite warehouse + Streamlit app.

**Design Decisions**
- KPI parity: SQL views mirror Python calculations for consistent reporting.
- KPI contract: formulas and targets are documented and configurable.
- Loss-first lens: downtime and scrap surfaced early via flags and charts.
- Testability: metrics and rollups are validated via automated tests.

**Operational Notes**
- Run `python scripts/run_etl.py` to refresh processed outputs and the warehouse.
- Update targets in `config/targets.yaml` to shift thresholds.
- Use `sql/schema.sql` and `sql/views.sql` when integrating with other BI tools.
