SELECT
    'Raw sales rows' AS check_name,
    COUNT(*) AS result
FROM raw_daily_sales

UNION ALL

SELECT
    'Rows matching SKU master exactly',
    COUNT(*)
FROM raw_daily_sales d
INNER JOIN sku_master s
    ON d.sku_id = s.sku_id

UNION ALL

SELECT
    'Rows matching after trimming and uppercasing SKU IDs',
    COUNT(*)
FROM raw_daily_sales d
INNER JOIN sku_master s
    ON UPPER(TRIM(d.sku_id)) = UPPER(TRIM(s.sku_id))

UNION ALL

SELECT
    'Festive weeks included in draft baseline (weeks 83–94)',
    COUNT(DISTINCT week_no)
FROM calendar
WHERE week_no BETWEEN 83 AND 94
  AND is_festive_week = 1;
