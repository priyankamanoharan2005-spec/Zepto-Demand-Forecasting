
import pandas as pd

# C3 - Prediction interval constants
RELATIVE_ERROR_MEAN = 0.019203439075671142
RELATIVE_ERROR_STD = 0.11149541506683144
INTERVAL_Z = 1.96

# Load project datasets
weekly = pd.read_csv("data/weekly_demand.csv")
sku_master = pd.read_csv("data/sku_master.csv")
calendar = pd.read_csv("data/calendar.csv")


def baseline(data, sku_id, week_no):
    """Calculate average non-festive demand from the previous 12 weeks."""

    history = data[
        (data["sku_id"] == sku_id) &
        (data["week_no"] >= week_no - 12) &
        (data["week_no"] < week_no) &
        (data["is_festive_week"] == 0)
    ]

    valid_sales = history["weekly_units"].dropna()

    if len(valid_sales) < 4:
        return None

    return valid_sales.mean()


def festive_multipliers(origin):
    """Calculate category-wise festive uplift using data up to origin."""

    festive_data = weekly[
        (weekly["is_festive_week"] == 1) &
        (weekly["week_no"] <= origin)
    ].copy()

    festive_data = festive_data.merge(
        sku_master[["sku_id", "category"]],
        on="sku_id",
        how="left"
    )

    ratios = []

    for _, row in festive_data.iterrows():

        normal_demand = baseline(
            weekly, row["sku_id"], row["week_no"]
        )

        if normal_demand is not None and normal_demand > 0:

            ratios.append({
                "category": row["category"],
                "festival_label": row["festival_label"],
                "festive_ratio": row["weekly_units"] / normal_demand
            })

    ratio_df = pd.DataFrame(ratios)

    return (
        ratio_df
        .groupby(["category", "festival_label"])["festive_ratio"]
        .mean()
        .reset_index(name="multiplier")
    )


def make_forecast(origin):
    """Generate a four-week forecast using baseline and festive multipliers."""

    multipliers = festive_multipliers(origin)

    future = calendar[
        calendar["week_no"].between(origin + 1, origin + 4)
    ][["week_no", "week_start", "festival_label"]].drop_duplicates()

    results = []
    cold_start = []

    for _, sku in sku_master.iterrows():

        sku_id = sku["sku_id"]
        category = sku["category"]

        base = baseline(weekly, sku_id, origin + 1)

        if base is None:
            cold_start.append(sku_id)
            continue

        price = weekly.loc[
            weekly["sku_id"] == sku_id, "price_inr"
        ].dropna().iloc[-1]

        for _, week in future.iterrows():

            festival = week["festival_label"]
            multiplier = 1.0

            if pd.notna(festival):

                match = multipliers[
                    (multipliers["category"] == category) &
                    (multipliers["festival_label"] == festival)
                ]

                if not match.empty:
                    multiplier = match["multiplier"].iloc[0]

            forecast_units = base * multiplier
            value_inr = forecast_units * price

            lower_units = forecast_units * (
                1 + RELATIVE_ERROR_MEAN - INTERVAL_Z * RELATIVE_ERROR_STD
            )

            upper_units = forecast_units * (
                1 + RELATIVE_ERROR_MEAN + INTERVAL_Z * RELATIVE_ERROR_STD
            )

            results.append({
                "sku_id": sku_id,
                "category": category,
                "week_no": week["week_no"],
                "week_start": week["week_start"],
                "festival_label": festival,
                "baseline_units": base,
                "multiplier": multiplier,
                "forecast_units": forecast_units,
                "lower_units": lower_units,
                "upper_units": upper_units,
                "price_inr": price,
                "value_inr": value_inr
            })

    return pd.DataFrame(results), cold_start
