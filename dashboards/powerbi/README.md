# Power BI Integration

This project exposes a SQLite warehouse that Power BI can connect to directly.

**Prerequisites**
- Run `python scripts/run_etl.py` to create `data/warehouse/ops_kpi.db`.

**Connect**
1. In Power BI Desktop, choose Get Data -> SQLite.
2. Select `data/warehouse/ops_kpi.db`.
3. Import `fact_kpi_daily` for KPI trend visuals.
4. Import `fact_production_shift` for shift-level analysis.

**Optional Views**
- SQL views are defined in `sql/views.sql`.
- Run the view script in a SQLite client or use Power BI Power Query to create view-based tables.

**Recommended Model**
- Set `date` to Date type in Power BI.
- Create a calendar table and relate it to `fact_kpi_daily[date]`.
- Use `plant` and `line` as slicers or dimension tables.

**Refresh Workflow**
1. Re-run `python scripts/run_etl.py` to update the SQLite file.
2. In Power BI, click Refresh.

**Starter Queries**
See `sql/kpi_queries.sql` for downtime, OEE trend, and scrap analyses.
