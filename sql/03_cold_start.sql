SELECT
    w.sku_id,
    COUNT(w.weekly_units) AS qualifying_week_count
FROM weekly_demand w
WHERE w.week_no BETWEEN 133 AND 144
  AND w.is_festive_week = 0
  AND w.weekly_units IS NOT NULL
GROUP BY w.sku_id
HAVING COUNT(w.weekly_units) < 4
ORDER BY w.sku_id;
