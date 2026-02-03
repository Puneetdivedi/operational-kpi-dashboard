# Contributing

Thanks for helping improve the Operational Performance & KPI Analytics Dashboard. This guide keeps contributions consistent and production-ready.

**Development Setup**
1. `python -m venv .venv`
2. `.\.venv\Scripts\Activate.ps1`
3. `pip install -r requirements.txt`
4. `pip install -r requirements-dev.txt`

**Quality Gates**
- Lint: `ruff check .`
- Tests: `pytest`

**Data Changes**
- Raw data contract is documented in `data/README.md`.
- KPI formulas are documented in `docs/kpi_definitions.md`.
- If you adjust formulas, update both Python and SQL views to maintain parity.

**Pull Requests**
- Keep changes focused and documented.
- Include tests for KPI logic or aggregation behavior where applicable.
- Update docs when behavior or data contracts change.
