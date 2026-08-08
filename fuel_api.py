# fuel_api.py

from datetime import datetime


# =========================================================
# CURRENT FUEL PRICES
# =========================================================
#
# This data is used ONLY for the Live Fuel Prices section.
#
# It is NOT taken from the historical prediction dataset.
#
# If you later connect a real fuel-price API, this dictionary
# can be replaced with API data.
# =========================================================

CURRENT_FUEL_PRICES = {

    # -----------------------------------------------------
    # TAMIL NADU
    # -----------------------------------------------------

    "Tamil Nadu": {

        "Chennai": {
            "petrol": 108.00,
            "diesel": 99.00
        },

        "Coimbatore": {
            "petrol": 108.00,
            "diesel": 99.00
        },

        "Madurai": {
            "petrol": 108.00,
            "diesel": 99.00
        },

        "Salem": {
            "petrol": 108.00,
            "diesel": 99.00
        },

        "Tiruchirappalli": {
            "petrol": 108.00,
            "diesel": 99.00
        },

        "Tirunelveli": {
            "petrol": 108.00,
            "diesel": 99.00
        }
    },


    # -----------------------------------------------------
    # DELHI
    # -----------------------------------------------------

    "Delhi": {

        "New Delhi": {
            "petrol": 102.12,
            "diesel": 95.20
        }
    },


    # -----------------------------------------------------
    # MAHARASHTRA
    # -----------------------------------------------------

    "Maharashtra": {

        "Mumbai": {
            "petrol": 111.21,
            "diesel": 99.82
        },

        "Pune": {
            "petrol": 104.00,
            "diesel": 90.00
        }
    },


    # -----------------------------------------------------
    # KARNATAKA
    # -----------------------------------------------------

    "Karnataka": {

        "Bengaluru": {
            "petrol": 111.68,
            "diesel": 99.56
        },

        "Mysuru": {
            "petrol": 111.68,
            "diesel": 99.56
        }
    },


    # -----------------------------------------------------
    # WEST BENGAL
    # -----------------------------------------------------

    "West Bengal": {

        "Kolkata": {
            "petrol": 113.51,
            "diesel": 99.82
        }
    },


    # -----------------------------------------------------
    # UTTAR PRADESH
    # -----------------------------------------------------

    "Uttar Pradesh": {

        "Lucknow": {
            "petrol": 94.69,
            "diesel": 87.81
        },

        "Noida": {
            "petrol": 94.77,
            "diesel": 87.90
        }
    },


    # -----------------------------------------------------
    # TELANGANA
    # -----------------------------------------------------

    "Telangana": {

        "Hyderabad": {
            "petrol": 107.46,
            "diesel": 95.70
        }
    }

}


# =========================================================
# GET ALL STATES
# =========================================================

def get_states():

    """
    Returns all available states.
    """

    return sorted(
        CURRENT_FUEL_PRICES.keys()
    )


# =========================================================
# GET CITIES FOR A STATE
# =========================================================

def get_cities(state):

    """
    Returns cities available for the selected state.
    """

    if not state:
        return []

    state_data = CURRENT_FUEL_PRICES.get(state)

    if not state_data:
        return []

    return sorted(
        state_data.keys()
    )


# =========================================================
# GET CURRENT FUEL PRICE
# =========================================================

def get_current_price(state, city):

    """
    Returns current petrol and diesel prices
    for the selected state and city.
    """

    # Check state
    if not state:
        return None

    # Check city
    if not city:
        return None

    # Get state data
    state_data = CURRENT_FUEL_PRICES.get(state)

    if not state_data:
        return None

    # Get city data
    city_data = state_data.get(city)

    if not city_data:
        return None

    # Current timestamp
    updated_time = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    # Return price information
    return {

        "state": state,

        "city": city,

        "petrol_price": float(
            city_data["petrol"]
        ),

        "diesel_price": float(
            city_data["diesel"]
        ),

        "last_updated": updated_time,

        "source": "Current Fuel Price Data"

    }


# =========================================================
# CHECK WHETHER STATE EXISTS
# =========================================================

def state_exists(state):

    """
    Checks whether a state is available.
    """

    return state in CURRENT_FUEL_PRICES


# =========================================================
# CHECK WHETHER CITY EXISTS
# =========================================================

def city_exists(state, city):

    """
    Checks whether a city exists for the selected state.
    """

    if state not in CURRENT_FUEL_PRICES:
        return False

    return city in CURRENT_FUEL_PRICES[state]