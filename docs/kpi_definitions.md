# KPI Definitions

All KPI calculations are performed in Python and mirrored in SQL views for parity. Rates are expressed as decimals (0.85 = 85%).

**Core KPIs**
- Availability = `runtime_minutes / planned_minutes`
- Performance = `(ideal_cycle_time_sec * units_produced) / (runtime_minutes * 60)`
- Quality = `good_units / units_produced`
- OEE = `Availability * Performance * Quality`

**Additional KPIs**
- Scrap Rate = `scrap_units / units_produced`
- Downtime % = `downtime_minutes / planned_minutes`
- Throughput per Hour = `units_produced / (runtime_minutes / 60)`
- On-Time Delivery = `orders_on_time / orders`

**Notes**
- Performance is capped at 1.2 in Python and SQL to reduce outlier skew.
- All divisions are safe-divided to avoid errors when denominators are zero.
