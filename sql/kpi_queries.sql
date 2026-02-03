-- Top downtime lines
SELECT
    plant,
    line,
    SUM(downtime_minutes) AS downtime_minutes
FROM fact_production_shift
GROUP BY plant, line
ORDER BY downtime_minutes DESC
LIMIT 10;

-- OEE trend
SELECT
    date,
    AVG(oee) AS oee
FROM v_kpi_daily
GROUP BY date
ORDER BY date;

-- Scrap rate by line
SELECT
    plant,
    line,
    AVG(scrap_rate) AS scrap_rate
FROM v_kpi_daily
GROUP BY plant, line
ORDER BY scrap_rate DESC;
