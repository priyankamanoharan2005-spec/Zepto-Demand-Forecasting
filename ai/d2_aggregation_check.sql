WITH raw_weekly AS (
    SELECT
        s.category,
        SUM(d.units_sold) AS raw_units
    FROM clean_daily_sales d
    JOIN sku_master s
      ON d.sku_id = s.sku_id
    JOIN calendar c
      ON d.sale_date = c.date
    WHERE c.week_no = 95
    GROUP BY s.category
),
standard_weekly AS (
    SELECT
        s.category,
        SUM(w.weekly_units) AS standard_units
    FROM weekly_demand w
    JOIN sku_master s
      ON w.sku_id = s.sku_id
    WHERE w.week_no = 95
    GROUP BY s.category
)
SELECT
    r.category,
    ROUND(r.raw_units, 2) AS raw_units,
    ROUND(w.standard_units, 2) AS standard_units
FROM raw_weekly r
JOIN standard_weekly w
  ON r.category = w.category
ORDER BY r.category;
