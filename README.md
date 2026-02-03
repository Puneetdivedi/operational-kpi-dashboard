# Operational Performance & KPI Analytics Dashboard

Production-grade operational analytics stack that turns shift-level manufacturing data into daily KPI intelligence. It ships with a Streamlit dashboard, a SQL model ready for Power BI, and a KPI engine that keeps Python and SQL calculations in sync.

**Tech Stack**
Python, SQLite, Streamlit, Plotly, Power BI-ready schema.

**Highlights**
- KPI engine for OEE, Availability, Performance, Quality, Scrap Rate, Downtime %, Throughput per Hour, and On-Time Delivery.
- Automated ETL: validation, aggregation, and loading into a SQLite warehouse.
- KPI contract and thresholds defined in configuration for consistent governance.
- Python + SQL parity: views mirror Python calculations for BI consistency.
- Loss-first analytics: downtime and scrap surfaced with flags and Pareto-style views.
- Testable metrics with CI-ready checks.

**Architecture**
```
Raw shift CSV -> Validation -> KPI transforms -> Daily aggregates
        -> SQLite warehouse -> Streamlit dashboard / Power BI
```

**Quickstart**
1. `python -m venv .venv`
2. `.\.venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. `python scripts/run_etl.py`
5. `streamlit run streamlit_app.py`

**Docker (Optional)**
1. `docker build -t ops-kpi-dashboard .`
2. `docker run -p 8501:8501 ops-kpi-dashboard`

**Data Refresh**
- Generate new sample data: `python scripts/generate_sample_data.py`
- Refresh KPIs and warehouse: `python scripts/run_etl.py`
- Print KPI summary: `python scripts/refresh_kpis.py`

**Configuration**
- KPI targets and thresholds: `config/targets.yaml`
- KPI definitions: `docs/kpi_definitions.md`
- Data validation rules: `src/opsdash/validation.py`
- Streamlit theme: `.streamlit/config.toml`

**Power BI**
Use the guide in `dashboards/powerbi/README.md` to connect to `data/warehouse/ops_kpi.db` and import tables or views.

**Project Structure**
- `streamlit_app.py` dashboard UI.
- `src/opsdash/` KPI library, ETL utilities, validation, and warehouse writer.
- `scripts/` automation for data generation and refresh.
- `data/` raw, processed, and warehouse outputs.
- `sql/` schema, views, and KPI queries for BI tooling.
- `docs/` architecture, KPI definitions, and data dictionary.
- `.github/workflows/ci.yml` CI pipeline.

**What Makes This Industry-Grade**
- KPI contract: definitions and targets are centralized and documented.
- Deterministic ETL: repeatable refresh with validation guards.
- Metric parity across Python and SQL to prevent BI drift.
- Readable, auditable data model with clear data dictionary.
- Test coverage for KPI logic and aggregation behavior.

**Testing and Quality**
1. `ruff check .`
2. `pytest`

**Contributing**
See `CONTRIBUTING.md` for setup, quality gates, and PR expectations.

**License**
MIT. See `LICENSE`.
