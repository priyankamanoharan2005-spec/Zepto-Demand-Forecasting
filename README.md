
# Zepto Demand Forecasting

## Project Overview

This project analyses historical Zepto sales data and builds a weekly demand forecasting model for 33 SKUs.

## A3 – Data Quality Log

### Cleaning rules applied

| Rule | Cleaning action | Rows affected | Check / evidence |
|---|---|---:|---|
| 1 | Removed exact duplicate rows | 50 removed | Rows reduced from 30,374 to 30,324 |
| 2 | Standardised SKU IDs by trimming spaces and converting to uppercase | 30,324 processed | Distinct SKUs reduced from 96 to 33 |
| 3 | Converted selling prices into whole-number INR values | 30,324 processed | Final missing price_inr values = 0 |
| 4 | Blanked units_sold values greater than 1,000 | 12 blanked | 12 outliers identified and blanked |
| 5 | Preserved other missing units_sold values | 242 preserved | 242 pre-existing blanks retained; final total = 254 |

### Final cleaned dataset

- Raw dataset rows: 30,374
- Cleaned dataset rows: 30,324
- Distinct SKUs: 33
- Missing units_sold values: 254
- Missing price_inr values: 0

### Why missing sales values were not replaced with zero

A blank units_sold value represents an unrecorded sales value, not necessarily zero sales.

Replacing missing values with zero would incorrectly assume that no units were sold. This could distort weekly demand calculations and lead to inaccurate forecasts.

Therefore, missing values were retained as blank values.

## Part B: Forecasting

### B2. Four-Week Forecast Summary

The main forecast was generated using origin week 144 for weeks 145–148.
The forecast covers 30 established SKUs. Cold-start SKUs SKU031, SKU032,
and SKU033 were excluded from the main forecast and handled separately.

| Forecast Week | Forecast Units | Forecast Value (INR) |
|---:|---:|---:|
| 145 | 17,603.73 | 6,908,890.52 |
| 146 | 23,751.02 | 9,592,994.66 |
| 147 | 29,851.68 | 12,222,899.36 |
| 148 | 16,500.80 | 6,245,978.77 |
| **Four-week total** | **87,707.23** | **34,970,763.31** |

Cold-start SKUs excluded from the main forecast: SKU031, SKU032, and SKU033.
Their forecasts are generated separately in `outputs/forecast_cold_start.csv`.

### B3. Top 3 SKUs by Category

The SQL query ranks SKUs within each category based on their
four-week forecast value. A window function calculates each SKU's
share of its category's total forecast value.

| Category | Rank | SKU ID | Four-week Forecast Value (INR) | Category Value Share (%) |
|---|---:|---|---:|---:|
| Beverages | 1 | SKU025 | 1,009,204.85 | 30.52% |
| Beverages | 2 | SKU024 | 860,388.74 | 26.02% |
| Beverages | 3 | SKU022 | 760,680.77 | 23.00% |
| Diyas & Decor | 1 | SKU012 | 1,070,670.31 | 37.12% |
| Diyas & Decor | 2 | SKU011 | 878,182.87 | 30.45% |
| Diyas & Decor | 3 | SKU015 | 363,876.34 | 12.62% |
| Dry Fruits | 1 | SKU006 | 1,938,768.07 | 24.49% |
| Dry Fruits | 2 | SKU007 | 1,894,293.36 | 23.93% |
| Dry Fruits | 3 | SKU008 | 1,609,152.36 | 20.33% |
| Snacks | 1 | SKU016 | 1,119,986.19 | 36.65% |
| Snacks | 2 | SKU020 | 591,581.14 | 19.36% |
| Snacks | 3 | SKU018 | 475,725.03 | 15.57% |
| Staples | 1 | SKU029 | 3,449,487.31 | 28.42% |
| Staples | 2 | SKU026 | 2,982,037.91 | 24.57% |
| Staples | 3 | SKU030 | 2,794,611.32 | 23.03% |
| Sweets | 1 | SKU005 | 1,582,578.83 | 27.90% |
| Sweets | 2 | SKU004 | 1,273,620.09 | 22.46% |
| Sweets | 3 | SKU002 | 1,254,076.05 | 22.11% |

Results are generated using `sql/02_rank_forecast.sql`
and saved in `outputs/top3_skus.csv`.

## Part C: Backtesting and Model Evaluation

### C1. Backtesting

The forecasting model was evaluated at three historical origins: weeks 94, 113, and 134.

- Total backtest observations: 360
- 30 SKUs tested at each origin
- 4 forecast weeks per origin
- Compared festive-adjusted forecasts against a no-uplift baseline.

Results saved in `outputs/backtest.csv`.

### C2. Forecast Accuracy

#### Overall MAPE

| Forecast Method | MAPE (%) |
|---|---:|
| Festive-adjusted model | 8.81 |
| No-uplift baseline | 16.22 |

The festive-adjusted model reduced overall MAPE by approximately 45.7%.

#### Festive vs Non-festive MAPE

| Week Type | Model MAPE (%) | Baseline MAPE (%) |
|---|---:|---:|
| Festive | 10.39 | 28.17 |
| Non-festive | 7.69 | 7.69 |

The festive adjustment improved forecast accuracy during festival weeks.

#### MAPE by Category

| Category | Model MAPE (%) | Baseline MAPE (%) |
|---|---:|---:|
| Beverages | 7.93 | 11.05 |
| Diyas & Decor | 10.07 | 20.11 |
| Dry Fruits | 10.10 | 18.59 |
| Snacks | 8.70 | 16.27 |
| Staples | 8.17 | 9.21 |
| Sweets | 7.92 | 22.10 |

The festive-adjusted model achieved lower MAPE in all six categories.

### C3. Prediction Intervals

Relative error was calculated as:

`e = (actual_units - forecast_units) / forecast_units`

| Metric | Result |
|---|---:|
| Mean relative error (μ) | 0.0192 |
| Standard deviation (s) | 0.1115 |
| Share within μ ± 1s | 66.94% |
| Share within μ ± 2s | 96.94% |
| Actuals inside prediction band | 96.67% |

Prediction bands were calculated using:

`lower = forecast × (1 + μ - 1.96s)`

`upper = forecast × (1 + μ + 1.96s)`

The prediction bands captured 96.67% of historical actual demand, showing good empirical coverage in the backtest.

The forecast output with prediction intervals is saved in `outputs/forecast_next4w.csv`.

---

## Part E: Model Card

### Forecast Purpose and Period

The model forecasts weekly demand for 30 established SKUs across six categories for weeks 145–148 (6 October–2 November 2025). It supports inventory planning and festive replenishment.

### Data Used

- Synthetic daily sales data covering 2 January 2023–5 October 2025.
- 33 SKUs across six categories.
- Cleaned weekly demand, SKU master and festival calendar.
- Forecast origin: week 144.

### Methodology

1. Calculate each SKU's baseline using the previous 12 weeks.
2. Exclude festive weeks and require at least four valid observations.
3. Calculate festive ratios using actual festive demand divided by baseline.
4. Average ratios by category and festival label using data up to the forecast origin.
5. Multiply SKU baselines by applicable festive multipliers to produce forecasts.

### Model Accuracy

- Overall MAPE: 8.81%, compared with 16.22% for the no-uplift baseline.
- Festive MAPE: 10.39%, compared with 28.17%.
- Non-festive MAPE: 7.69%.
- Historical actuals inside prediction bands: 96.67%.

### Drift Risks and Refit Triggers

1. **Demand accuracy drift:** Refit if rolling four-week backtest MAPE exceeds 12%.
2. **Festive pattern drift:** Review and refit festive multipliers if a newly observed category-festival ratio differs by more than 20% from the stored multiplier.
3. **Data quality drift:** Investigate and rerun cleaning if missing weekly demand exceeds 5% of expected SKU-week observations in a four-week period.

### Limitations

1. The dataset is synthetic and may not represent real customer purchasing behaviour.
2. Each festival has only two or three historical occurrences, limiting the reliability of festive multipliers.
3. New SKUs have limited history and cannot satisfy the main model's four-week baseline requirement. Their forecasts are less reliable.

---

## E5 – Reproducibility and Run Instructions

### Requirements

- Python 3
- pandas
- numpy
- sqlite3 (Python standard library)

Install dependencies:

    pip install pandas numpy

### Project Run Order

Run commands from the project root directory.

**1. Generate raw datasets**

    python generate_data.py

**2. Clean daily sales data**

    python clean_data.py

**3. Generate weekly demand**

    python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv

**4. Generate the main forecast**

    python -c "from forecast import make_forecast; f, c = make_forecast(144); f.to_csv('outputs/forecast_next4w.csv', index=False)"

**5. Generate top-three SKU ranking**

    python run_sql.py sql/02_rank_forecast.sql outputs/top3_skus.csv

**6. Run historical backtesting**

    python backtest.py

**7. Generate cold-start outputs**

In Capstone_Learning_Notebook.ipynb, run the cold-start forecast, Navratri reality-check, and prediction-interval analysis cells, followed by the cell that saves the three output files.

These generate:
- outputs/forecast_cold_start.csv
- outputs/cold_start_reality_check.csv
- outputs/cold_start_intervals.csv

Run the cold-start SQL separately:

    python run_sql.py sql/03_cold_start.sql

### Repository Structure

| File or folder | Purpose |
|---|---|
| generate_data.py | Generates synthetic datasets |
| clean_data.py | Cleans raw sales data |
| run_sql.py | Executes SQL queries |
| forecast.py | Contains forecasting functions |
| backtest.py | Evaluates forecast accuracy |
| Capstone_Learning_Notebook.ipynb | Documents project workflow |
| data/ | Project datasets |
| sql/ | SQL queries |
| outputs/ | Forecast and evaluation results |
| ai/ | AI prompt library and SQL audit |
| docs/ | Decision memo |
| AI_LOG.md | AI usage documentation |

All project paths are relative to the repository root.

## Pasted Script Output

### 1. Generate Raw Data
```text
30374 raw rows written
```

### 2. Clean Daily Sales Data
```text
Cleaned dataset saved: data/clean_daily_sales.csv
Shape: (30324, 4)
Distinct SKUs: 33
Missing units_sold: 254
Missing price_inr: 0
```

### 3. Generate Weekly Demand
```text
sku_id  week_no week_start  is_festive_week  festival_label  weekly_units  price_inr
SKU001  1       2023-01-02  0                None            182.000000    560.0
SKU001  2       2023-01-09  0                None            157.000000    560.0
SKU001  3       2023-01-16  0                None            149.000000    560.0
...
SKU030  144     2025-09-29  1                Navratri        1224.000000   580.0
SKU031  141     2025-09-08  0                None            571.000000    625.0
SKU032  141     2025-09-08  0                None            565.000000    480.0
SKU033  141     2025-09-08  0                None            274.000000    185.0
```

### 4. Generate Main Forecast
```text
Forecast output: outputs/forecast_next4w.csv
Shape: (120, 12)
```

### 5. Top-Three SKU Ranking
```text
sku_id  category       category_rank  total_forecast_value  category_value_share_pct
SKU025  Beverages      1              1.009205e+06          30.52
SKU024  Beverages      2              8.603887e+05          26.02
SKU022  Beverages      3              7.606808e+05          23.00
SKU012  Diyas & Decor  1              1.070670e+06          37.12
SKU011  Diyas & Decor  2              8.781829e+05          30.45
SKU015  Diyas & Decor  3              3.638763e+05          12.62
SKU006  Dry Fruits     1              1.938768e+06          24.49
SKU007  Dry Fruits     2              1.894293e+06          23.93
SKU008  Dry Fruits     3              1.609152e+06          20.33
SKU016  Snacks         1              1.119986e+06          36.65
SKU020  Snacks         2              5.915811e+05          19.36
SKU018  Snacks         3              4.757250e+05          15.57
SKU029  Staples        1              3.449487e+06          28.42
SKU026  Staples        2              2.982038e+06          24.57
SKU030  Staples        3              2.794611e+06          23.03
SKU005  Sweets         1              1.582579e+06          27.90
SKU004  Sweets         2              1.273620e+06          22.46
SKU002  Sweets         3              1.254076e+06          22.11
```

### 6. Historical Backtesting
```text
Backtest shape: (360, 17)
Forecast origins: [94, 113, 134]
Rows per origin:
94     120
113    120
134    120
Backtest saved successfully!
```

### 7. Cold-Start SQL
```text
sku_id  qualifying_week_count
SKU031  2
SKU032  2
SKU033  2
```
