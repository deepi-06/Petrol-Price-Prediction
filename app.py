from flask import Flask, render_template, request, jsonify
import pandas as pd
import os
from datetime import datetime, timedelta

from fuel_api import (
    get_states as fuel_get_states,
    get_cities as fuel_get_cities,
    get_current_price
)

app = Flask(__name__)

# =========================================================
# CONFIGURATION
# =========================================================

DATASET_PATH = os.path.join(
    "dataset",
    "india_fuel_prices_daily.csv"
)

# =========================================================
# LOAD DATASET
# =========================================================

df = None

if os.path.exists(DATASET_PATH):

    try:
        df = pd.read_csv(DATASET_PATH)

        if "date" in df.columns:
            df["date"] = pd.to_datetime(
                df["date"],
                errors="coerce"
            )

        print("======================================")
        print("✅ Dataset loaded successfully")
        print(f"📊 Total records: {len(df)}")
        print("======================================")

    except Exception as e:

        print("❌ Error loading dataset:")
        print(e)

else:

    print("❌ Dataset not found:")
    print(DATASET_PATH)


# =========================================================
# DATASET FUNCTIONS
# =========================================================

def get_dataset_states():

    if df is None:
        return []

    if "state" not in df.columns:
        return []

    return sorted(
        df["state"]
        .dropna()
        .unique()
        .tolist()
    )


def get_dataset_cities(state):

    if df is None:
        return []

    if not state:
        return []

    if "state" not in df.columns:
        return []

    if "city" not in df.columns:
        return []

    return sorted(
        df[df["state"] == state]["city"]
        .dropna()
        .unique()
        .tolist()
    )


def get_city_history(state, city):

    if df is None:
        return pd.DataFrame()

    if not state or not city:
        return pd.DataFrame()

    data = df[
        (df["state"] == state) &
        (df["city"] == city)
    ].copy()

    if data.empty:
        return pd.DataFrame()

    return data.sort_values("date")


# =========================================================
# GET YESTERDAY PRICE
# =========================================================

def get_yesterday_price(state, city):

    history = get_city_history(
        state,
        city
    )

    if history.empty:
        return None

    column = "petrol_price_inr_per_litre"

    if column not in history.columns:
        return None

    history = history.dropna(
        subset=[column]
    )

    if len(history) < 2:
        return None

    history = history.sort_values("date")

    return round(
        float(history.iloc[-2][column]),
        2
    )


# =========================================================
# PREDICT TOMORROW PRICE
# =========================================================

def predict_tomorrow_price(
    state,
    city,
    today_price
):

    history = get_city_history(
        state,
        city
    )

    if history.empty:
        return round(float(today_price), 2)

    column = "petrol_price_inr_per_litre"

    if column not in history.columns:
        return round(float(today_price), 2)

    history = history.dropna(
        subset=[column]
    )

    if len(history) < 2:
        return round(float(today_price), 2)

    history = history.sort_values("date")

    history["price_change"] = (
        history[column].diff()
    )

    changes = (
        history["price_change"]
        .dropna()
        .tail(30)
    )

    if changes.empty:
        return round(float(today_price), 2)

    average_change = float(
        changes.mean()
    )

    # Limit extreme prediction changes
    average_change = max(
        min(average_change, 2.00),
        -2.00
    )

    predicted_price = (
        float(today_price)
        + average_change
    )

    return round(
        predicted_price,
        2
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/")
def dashboard():

    total_records = 0
    total_states = 0
    total_cities = 0

    avg_petrol = 0
    avg_diesel = 0

    highest_petrol = 0
    lowest_petrol = 0

    petrol_labels = []
    petrol_values = []

    diesel_labels = []
    diesel_values = []

    if df is not None:

        total_records = len(df)

        if "state" in df.columns:
            total_states = int(
                df["state"].nunique()
            )

        if "city" in df.columns:
            total_cities = int(
                df["city"].nunique()
            )

        petrol_column = (
            "petrol_price_inr_per_litre"
        )

        diesel_column = (
            "diesel_price_inr_per_litre"
        )

        # ---------------------------------------------
        # Petrol statistics
        # ---------------------------------------------

        if petrol_column in df.columns:

            avg_petrol = round(
                df[petrol_column].mean(),
                2
            )

            highest_petrol = round(
                df[petrol_column].max(),
                2
            )

            lowest_petrol = round(
                df[petrol_column].min(),
                2
            )

        # ---------------------------------------------
        # Diesel statistics
        # ---------------------------------------------

        if diesel_column in df.columns:

            avg_diesel = round(
                df[diesel_column].mean(),
                2
            )

        # ---------------------------------------------
        # Petrol chart
        # ---------------------------------------------

        if (
            "date" in df.columns
            and petrol_column in df.columns
        ):

            chart_data = (
                df[
                    [
                        "date",
                        petrol_column
                    ]
                ]
                .dropna()
                .sort_values("date")
                .tail(30)
            )

            petrol_labels = [
                d.strftime("%d-%m")
                for d in chart_data["date"]
            ]

            petrol_values = [
                round(float(v), 2)
                for v in chart_data[
                    petrol_column
                ]
            ]

        # ---------------------------------------------
        # Diesel chart
        # ---------------------------------------------

        if (
            "date" in df.columns
            and diesel_column in df.columns
        ):

            chart_data = (
                df[
                    [
                        "date",
                        diesel_column
                    ]
                ]
                .dropna()
                .sort_values("date")
                .tail(30)
            )

            diesel_labels = [
                d.strftime("%d-%m")
                for d in chart_data["date"]
            ]

            diesel_values = [
                round(float(v), 2)
                for v in chart_data[
                    diesel_column
                ]
            ]

    return render_template(
        "dashboard.html",

        total_records=total_records,
        total_states=total_states,
        total_cities=total_cities,

        avg_petrol=avg_petrol,
        avg_diesel=avg_diesel,

        highest_petrol=highest_petrol,
        lowest_petrol=lowest_petrol,

        petrol_labels=petrol_labels,
        petrol_values=petrol_values,

        diesel_labels=diesel_labels,
        diesel_values=diesel_values
    )


# =========================================================
# LIVE PRICE PREDICTION
# =========================================================

@app.route(
    "/live",
    methods=["GET", "POST"]
)
def live():

    states = fuel_get_states()

    state_city_map = {
        state: fuel_get_cities(state)
        for state in states
    }

    selected_state = ""
    selected_city = ""

    price_data = None
    error = None

    tomorrow_price = None
    yesterday_price = None
    price_difference = None

    prediction_date = None

    # =====================================================
    # GET / POST VALUES
    # =====================================================

    if request.method == "POST":

        selected_state = request.form.get(
            "state",
            ""
        ).strip()

        selected_city = request.form.get(
            "city",
            ""
        ).strip()

    else:

        selected_state = request.args.get(
            "state",
            ""
        ).strip()

        selected_city = request.args.get(
            "city",
            ""
        ).strip()

    # =====================================================
    # PRICE SEARCH
    # =====================================================

    if selected_state and selected_city:

        try:

            # ---------------------------------------------
            # First use current fuel price
            # ---------------------------------------------

            price_data = get_current_price(
                selected_state,
                selected_city
            )

        except Exception as e:

            print(
                "❌ Fuel API error:",
                e
            )

            price_data = None

        # =================================================
        # DATASET FALLBACK
        # =================================================

        if not price_data:

            history = get_city_history(
                selected_state,
                selected_city
            )

            if not history.empty:

                latest = history.iloc[-1]

                price_data = {

                    "state": selected_state,

                    "city": selected_city,

                    "petrol_price": round(
                        float(
                            latest[
                                "petrol_price_inr_per_litre"
                            ]
                        ),
                        2
                    ),

                    "diesel_price": round(
                        float(
                            latest[
                                "diesel_price_inr_per_litre"
                            ]
                        ),
                        2
                    ),

                    "last_updated":
                        latest["date"].strftime(
                            "%Y-%m-%d"
                        ),

                    "source":
                        "Latest Dataset",

                    "note":
                        "Current price unavailable. "
                        "Showing the latest available "
                        "dataset price."
                }

        # =================================================
        # CALCULATE TOMORROW PRICE
        # =================================================

        if price_data:

            today_price = float(
                price_data["petrol_price"]
            )

            # Yesterday
            yesterday_price = (
                get_yesterday_price(
                    selected_state,
                    selected_city
                )
            )

            # Difference
            if yesterday_price is not None:

                price_difference = round(
                    today_price -
                    yesterday_price,
                    2
                )

            # Tomorrow
            tomorrow_price = (
                predict_tomorrow_price(
                    selected_state,
                    selected_city,
                    today_price
                )
            )

            prediction_date = (
                datetime.now()
                + timedelta(days=1)
            ).strftime(
                "%d-%m-%Y"
            )

        else:

            error = (
                "Fuel price is currently "
                "unavailable for the selected "
                "State and City."
            )

    elif request.method == "POST":

        error = (
            "Please select both State and City."
        )

    # =====================================================
    # RENDER
    # =====================================================

    return render_template(
        "live_prices.html",

        states=states,

        state_city_map=state_city_map,

        selected_state=selected_state,

        selected_city=selected_city,

        price_data=price_data,

        error=error,

        yesterday_price=yesterday_price,

        price_difference=price_difference,

        tomorrow_price=tomorrow_price,

        prediction_date=prediction_date
    )


# =========================================================
# CITY API
# =========================================================

@app.route("/get-cities")
def get_city_list():

    state = request.args.get(
        "state",
        ""
    ).strip()

    cities = fuel_get_cities(
        state
    )

    return jsonify(cities)


# =========================================================
# HISTORICAL DATA
# =========================================================

@app.route("/history")
def history():

    history_data = []

    if df is not None:

        history_data = (
            df
            .sort_values("date")
            .tail(100)
            .to_dict(
                orient="records"
            )
        )

    return render_template(
        "history.html",
        history=history_data
    )


# =========================================================
# MARKET PRICE
# =========================================================

@app.route("/market")
def market():

    summary = {

        "highest": 0,
        "lowest": 0,
        "average": 0,
        "diesel_avg": 0
    }

    if df is not None:

        petrol_column = (
            "petrol_price_inr_per_litre"
        )

        diesel_column = (
            "diesel_price_inr_per_litre"
        )

        if petrol_column in df.columns:

            summary["highest"] = round(
                df[petrol_column].max(),
                2
            )

            summary["lowest"] = round(
                df[petrol_column].min(),
                2
            )

            summary["average"] = round(
                df[petrol_column].mean(),
                2
            )

        if diesel_column in df.columns:

            summary["diesel_avg"] = round(
                df[diesel_column].mean(),
                2
            )

    return render_template(
        "market_summary.html",
        summary=summary
    )


# =========================================================
# 404 ERROR
# =========================================================

@app.errorhandler(404)
def page_not_found(error):

    return (
        "404 - Page Not Found",
        404
    )


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    print()
    print("==========================================")
    print("🚗 PETROL PRICE PREDICTION DASHBOARD")
    print("==========================================")
    print("🏠 Dashboard       : /")
    print("⛽ Live Price      : /live")
    print("📊 Historical Data : /history")
    print("📈 Market Price    : /market")
    print("==========================================")
    print()

    app.run(
        debug=True
    )