WITH sku_revenue AS (
    SELECT
        sku_id,
        category,
        SUM(value_inr) AS total_forecast_value
    FROM forecast_next4w
    GROUP BY sku_id, category
),
ranked AS (
    SELECT
        sku_id,
        category,
        total_forecast_value,
        RANK() OVER (
            PARTITION BY category
            ORDER BY total_forecast_value DESC
        ) AS category_rank,
        SUM(total_forecast_value) OVER (
            PARTITION BY category
        ) AS category_total
    FROM sku_revenue
)
SELECT
    sku_id,
    category,
    category_rank,
    total_forecast_value,
    ROUND(100.0 * total_forecast_value / category_total, 2)
        AS category_value_share_pct
FROM ranked
WHERE category_rank <= 3
ORDER BY category, category_rank;
