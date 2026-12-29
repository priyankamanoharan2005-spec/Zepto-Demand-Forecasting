# D2 – SQL Draft Audit

## Original query results

| Category | Original uplift |
|---|---:|
| Beverages | 1.12 |
| Diyas & Decor | 1.49 |
| Dry Fruits | 1.64 |
| Snacks | 1.36 |
| Staples | 1.02 |
| Sweets | 1.48 |

## Defects identified and fixes

### 1. Incorrect SKU join
**Evidence:** The raw join matched only 28,225 of 30,374 rows. After trimming spaces and converting SKU IDs to uppercase, all 30,374 rows matched.

**Fix:** Normalize SKU IDs using TRIM and UPPER, and use the cleaned dataset.

### 2. Incorrect demand aggregation
**Evidence:** For week 95, Beverages had 3,587 raw units compared with 3,756.33 standardized weekly units. The other category totals matched in this comparison.

**Fix:** Use weekly_demand.weekly_units, which follows the project's weekly demand definition.

### 3. Festive weeks included in the baseline
**Evidence:** Four festive weeks occurred within weeks 83–94. The original query did not exclude them.

**Fix:** Filter the baseline using is_festive_week = 0.

### 4. Category-level rather than SKU-level uplift
**Evidence:** The original query calculated a ratio using category totals and category baseline averages. It did not calculate individual SKU ratios.

**Fix:** Calculate each eligible SKU's event-to-baseline ratio first, then average those ratios within each category.

### 5. No minimum baseline-history requirement
**Evidence:** The original query did not check the number of valid non-festive observations for each SKU.

**Fix:** Require at least four valid non-festive weekly observations using HAVING COUNT(weekly_units) >= 4.

### 6. Event label was misleading
**Evidence:** Calendar week 95 (starting 21 October 2024) is labelled "Diwali run-up", not "Diwali".

**Fix:** Describe the analysis as Diwali run-up uplift.

## Before-and-after comparison

| Category | Original | Corrected |
|---|---:|---:|
| Beverages | 1.12 | 1.10 |
| Diyas & Decor | 1.49 | 2.28 |
| Dry Fruits | 1.64 | 1.66 |
| Snacks | 1.36 | 1.44 |
| Staples | 1.02 | 1.07 |
| Sweets | 1.48 | 1.63 |

## Explanation

The original query used raw category-level daily totals and included festive weeks in its baseline. The corrected query uses standardized weekly demand, excludes festive baseline weeks, applies SKU-level eligibility, and averages SKU-level uplift ratios by category. Therefore, the corrected results are not directly equivalent to the original category-level ratios.
