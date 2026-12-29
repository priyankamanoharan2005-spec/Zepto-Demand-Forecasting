
import pandas as pd
from forecast import make_forecast, weekly

def ape(actual, forecast):
    """Absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100

origins = [94, 113, 134]
results = []

for origin in origins:

    forecast, cold_start = make_forecast(origin)

    actual = weekly[
        (weekly["week_no"] > origin) &
        (weekly["week_no"] <= origin + 4)
    ][["sku_id", "week_no", "weekly_units"]]

    test = forecast.merge(
        actual,
        on=["sku_id", "week_no"],
        how="inner"
    )

    test["no_uplift_units"] = test["baseline_units"]

    test["model_ape"] = test.apply(
        lambda row: ape(row["weekly_units"], row["forecast_units"]),
        axis=1
    )

    test["no_uplift_ape"] = test.apply(
        lambda row: ape(row["weekly_units"], row["no_uplift_units"]),
        axis=1
    )

    test["origin"] = origin

    results.append(test)

backtest = pd.concat(results, ignore_index=True)

backtest = backtest.rename(
    columns={"weekly_units": "actual_units"}
)

backtest.to_csv("outputs/backtest.csv", index=False)

print("Backtest shape:", backtest.shape)
print("Forecast origins:", backtest["origin"].unique())
print("Rows per origin:")
print(backtest.groupby("origin").size())
print("\nBacktest saved successfully!")
