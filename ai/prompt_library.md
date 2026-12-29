
# AI Prompt Library

## D1. Prompt for Festive-Uplift Multipliers

### Task

Calculate festive demand ratios and category-level festive multipliers using the R2 baseline, R3 festive ratio and R4 multiplier definitions.

### Context

The project forecasts weekly demand for Zepto product SKUs.

Available tables and columns:

**weekly_demand.csv**

| Column | Type |
|---|---|
| sku_id | TEXT |
| week_no | INTEGER |
| week_start | TEXT |
| is_festive_week | INTEGER |
| festival_label | TEXT |
| weekly_units | REAL |
| price_inr | REAL |

**sku_master.csv**

| Column | Type |
|---|---|
| sku_id | TEXT |
| sku_name | TEXT |
| category | TEXT |
| launch_date | TEXT |

**calendar.csv**

| Column | Type |
|---|---|
| date | TEXT |
| week_no | INTEGER |
| week_start | TEXT |
| is_festive_week | INTEGER |
| festival_label | TEXT |

### Constraints

1. Use only the columns listed above. Do not invent additional columns.
2. Join weekly_demand with sku_master using sku_id to obtain category.
3. For a SKU and week W, calculate the R2 baseline as the mean weekly_units of its non-festive weeks among weeks W-12 to W-1.
4. A SKU qualifies only when it has at least four valid non-festive weeks in that window.
5. Exclude SKUs with fewer than four qualifying weeks from the main forecast calculation.
6. Calculate the R3 festive ratio as festive-week weekly_units divided by that week's R2 baseline.
7. Calculate the R4 multiplier as the mean R3 ratio for each category and festival_label.
8. Include only festive observations with week_no less than or equal to the forecast origin O.
9. Never use observations after origin O. Prevent future-data leakage.
10. Exclude missing or non-positive baselines from ratio calculations.
11. Do not replace missing weekly demand with zero.
12. Do not assume a multiplier of 1 when historical evidence is missing. Report missing combinations separately.
13. List assumptions instead of guessing.

### Format

Return:

1. A baseline table containing sku_id, week_no, baseline_units and qualifying_week_count.
2. A festive-ratio table containing sku_id, category, week_no, festival_label, weekly_units, baseline_units and festive_ratio.
3. A multiplier table containing category, festival_label, multiplier and observation_count.
4. A list of cold-start SKUs and missing category-festival combinations.
5. A short explanation of the calculation and any assumptions.

Use numeric values with suitable rounding and clearly identify the forecast origin.

---

## Prompt: SQL Draft Audit and Correction

### Name
SQL Draft Audit and Correction

### Use When
Reviewing an AI-generated SQL query before using it in a demand forecasting project.

### Inputs
- {original_sql}
- {table_names_and_schemas}
- {data_quality_rules}
- {business_question}
- {expected_calculation_method}
- {sample_query_outputs}

### Prompt
Act as a senior data analyst reviewing a SQL query.

1. Execute and inspect the original query logically.
2. Identify at least five potential defects.
3. For every defect, provide its name, numerical or query-based evidence, and correction.
4. Check joins, data types, missing values, aggregation levels, filters, date ranges, and eligibility rules.
5. Rewrite the query using cleaned and standardized tables.
6. Follow the specified business calculation method.
7. Compare original and corrected results by category.
8. Explain why the results differ.
9. Do not invent results. Clearly identify checks that require execution.

### Check Before Sending
- [ ] Are SKU IDs normalized before joining?
- [ ] Are the correct cleaned tables being used?
- [ ] Does the aggregation follow the defined demand calculation?
- [ ] Are festive weeks excluded from baseline calculations where required?
- [ ] Is the minimum number of valid observations enforced?
- [ ] Is the calculation performed at the correct SKU or category level?
- [ ] Are event dates and festival labels verified against the calendar?
- [ ] Are NULL and zero values handled correctly?
- [ ] Are original and corrected results compared?
- [ ] Has every identified defect been supported by evidence?
