# AI Usage Log

## 1. Data Cleaning and Preparation

- **Tool:** ChatGPT
- **Asked:** Help with data-cleaning rules, missing values, SKU normalization and price conversion.
- **Checked:** Row counts, missing-value counts, distinct SKU IDs and converted prices.
- **Changed:** Applied cleaning rules and verified the cleaned dataset.

## 2. Forecasting Model

- **Tool:** ChatGPT
- **Asked:** Help implement the 12-week baseline, festive ratios and category multipliers.
- **Checked:** Forecast dimensions, forecast weeks, cold-start SKUs and output columns.
- **Changed:** Implemented and tested the forecasting functions.

## 3. Backtesting and Evaluation

- **Tool:** ChatGPT
- **Asked:** Help create historical backtests, calculate MAPE and prediction intervals.
- **Checked:** Backtest shape, forecast accuracy, residual statistics and prediction-band coverage.
- **Changed:** Created backtesting outputs and documented evaluation results.

## 4. SQL Draft Audit

- **Tool:** ChatGPT
- **Asked:** Help identify SQL defects and develop a corrected query.
- **Checked:** Raw join counts, festive-week counts, aggregation comparisons and corrected uplift results.
- **Changed:** Created SQL diagnostics, corrected SQL and documented six audit findings.

## 5. Cold-Start Forecasting

- **Tool:** ChatGPT
- **Asked:** Help forecast new SKUs with limited history and evaluate uncertainty.
- **Checked:** Eligible historical weeks, forecast values, Navratri APE and baseline intervals.
- **Changed:** Created cold-start forecasts, reality-check results and confidence intervals.

## 6. Documentation

- **Tool:** ChatGPT
- **Asked:** Help prepare the decision memo, README model card and reusable prompts.
- **Checked:** Forecast figures, evaluation metrics and documented assumptions.
- **Changed:** Prepared project documentation and audit records.

## Analysis Limitations

- The dataset is synthetic and cannot establish actual customer behaviour.
- Historical festival observations are limited.
- Cold-start SKUs have only two qualifying non-festive observations.
- The Navratri reality check uses multipliers that include the tested weeks, so it is not independent validation.
- The model cannot explain external causes of demand changes.
