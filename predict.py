import joblib
import pandas as pd

# ============================
# Load Trained Model
# ============================

model = joblib.load("model.pkl")
label_encoders = joblib.load("label_encoders.pkl")


# ============================
# Predict Petrol Price
# ============================

def predict_petrol_price(
    city,
    state,
    diesel_price,
    petrol_vat,
    diesel_vat,
    is_long_freeze
):

    # Encode City
    city = label_encoders["city"].transform([city])[0]

    # Encode State
    state = label_encoders["state"].transform([state])[0]

    # Create Input DataFrame
    input_data = pd.DataFrame({

        "city":[city],

        "state":[state],

        "diesel_price_inr_per_litre":[diesel_price],

        "state_vat_petrol_pct":[petrol_vat],

        "state_vat_diesel_pct":[diesel_vat],

        "is_long_freeze":[is_long_freeze]

    })

    prediction = model.predict(input_data)

    return round(float(prediction[0]),2)


# ============================
# Test
# ============================

if __name__ == "__main__":

    result = predict_petrol_price(

        city="Chennai",

        state="Tamil Nadu",

        diesel_price=94.52,

        petrol_vat=28,

        diesel_vat=18,

        is_long_freeze=0

    )

    print("Predicted Petrol Price:", result)