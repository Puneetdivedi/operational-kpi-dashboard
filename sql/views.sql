CREATE VIEW IF NOT EXISTS v_kpi_daily AS
SELECT
    date,
    plant,
    line,
    SUM(planned_minutes) AS planned_minutes,
    SUM(runtime_minutes) AS runtime_minutes,
    SUM(downtime_minutes) AS downtime_minutes,
    SUM(units_produced) AS units_produced,
    SUM(good_units) AS good_units,
    SUM(scrap_units) AS scrap_units,
    SUM(ideal_cycle_time_sec * units_produced) / NULLIF(SUM(units_produced), 0) AS ideal_cycle_time_sec,
    SUM(orders) AS orders,
    SUM(orders_on_time) AS orders_on_time,
    SUM(runtime_minutes) * 1.0 / NULLIF(SUM(planned_minutes), 0) AS availability,
    MIN(
        SUM(ideal_cycle_time_sec * units_produced) / NULLIF(SUM(runtime_minutes) * 60.0, 0),
        1.2
    ) AS performance,
    SUM(good_units) * 1.0 / NULLIF(SUM(units_produced), 0) AS quality,
    (SUM(runtime_minutes) * 1.0 / NULLIF(SUM(planned_minutes), 0))
        * MIN(
            SUM(ideal_cycle_time_sec * units_produced) / NULLIF(SUM(runtime_minutes) * 60.0, 0),
            1.2
        )
        * (SUM(good_units) * 1.0 / NULLIF(SUM(units_produced), 0)) AS oee,
    SUM(scrap_units) * 1.0 / NULLIF(SUM(units_produced), 0) AS scrap_rate,
    SUM(downtime_minutes) * 1.0 / NULLIF(SUM(planned_minutes), 0) AS downtime_pct,
    SUM(units_produced) * 1.0 / NULLIF(SUM(runtime_minutes) / 60.0, 0) AS throughput_per_hour,
    SUM(orders_on_time) * 1.0 / NULLIF(SUM(orders), 0) AS on_time_delivery
FROM fact_production_shift
GROUP BY date, plant, line;
