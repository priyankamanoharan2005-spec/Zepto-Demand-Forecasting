WITH sku_baseline AS (
    SELECT
        w.sku_id,
        s.category,
        AVG(w.weekly_units) AS baseline_units,
        COUNT(w.weekly_units) AS n_weeks
    FROM weekly_demand w
    JOIN sku_master s
      ON w.sku_id = s.sku_id
    WHERE w.week_no BETWEEN 83 AND 94
      AND w.is_festive_week = 0
      AND w.weekly_units IS NOT NULL
      AND w.weekly_units > 0
    GROUP BY w.sku_id, s.category
    HAVING COUNT(w.weekly_units) >= 4
),
event_week AS (
    SELECT
        sku_id,
        weekly_units AS event_units
    FROM weekly_demand
    WHERE week_no = 95
),
sku_uplift AS (
    SELECT
        b.category,
        b.sku_id,
        b.baseline_units,
        e.event_units,
        e.event_units / b.baseline_units AS uplift
    FROM sku_baseline b
    JOIN event_week e
      ON b.sku_id = e.sku_id
)
SELECT
    category,
    COUNT(*) AS eligible_skus,
    ROUND(AVG(event_units), 2) AS avg_event_units,
    ROUND(AVG(baseline_units), 2) AS avg_baseline_units,
    ROUND(AVG(uplift), 2) AS corrected_uplift
FROM sku_uplift
GROUP BY category
ORDER BY category;
