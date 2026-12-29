SELECT
    week_no,
    week_start,
    is_festive_week,
    festival_label
FROM calendar
WHERE week_no BETWEEN 83 AND 95
ORDER BY week_no;

SELECT
    s.category,
    ROUND(SUM(d.units_sold), 2) AS raw_daily_sum,
    ROUND(SUM(w.weekly_units), 2) AS standardized_weekly_units
FROM clean_daily_sales d
JOIN sku_master s
    ON UPPER(TRIM(d.sku_id)) = UPPER(TRIM(s.sku_id))
JOIN calendar c
    ON d.sale_date = c.date
JOIN weekly_demand w
    ON UPPER(TRIM(d.sku_id)) = UPPER(TRIM(w.sku_id))
   AND c.week_no = w.week_no
WHERE c.week_no = 95
GROUP BY s.category
ORDER BY s.category;
