import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("=" * 50)
print("AI PETROL PRICE PREDICTION MODEL TRAINING")
print("=" * 50)

# ==================================================
# Load Dataset
# ==================================================

DATASET_PATH = "dataset/india_fuel_prices_daily.csv"

df = pd.read_csv(DATASET_PATH)

print("\nDataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

# ==================================================
# Remove Missing Values
# ==================================================

df = df.dropna()

# ==================================================
# Remove Duplicate Rows
# ==================================================

df = df.drop_duplicates()

# ==================================================
# Convert Date Column
# ==================================================

df["date"] = pd.to_datetime(df["date"])

df["day"] = df["date"].dt.day
df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year

# ==================================================
# Label Encoding
# ==================================================

city_encoder = LabelEncoder()
state_encoder = LabelEncoder()

df["city"] = city_encoder.fit_transform(df["city"])
df["state"] = state_encoder.fit_transform(df["state"])

# Save Encoders
joblib.dump(
    {
        "city": city_encoder,
        "state": state_encoder
    },
    "label_encoders.pkl"
)

print("Label Encoders Saved Successfully!")

# ==================================================
# Feature Selection
# ==================================================

X = df[
    [
        "day",
        "month",
        "year",
        "city",
        "state",
        "diesel_price_inr_per_litre",
        "state_vat_petrol_pct",
        "state_vat_diesel_pct",
        "is_long_freeze"
    ]
]

y = df["petrol_price_inr_per_litre"]

# ==================================================
# Train Test Split
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ==================================================
# Train Model
# ==================================================

model = RandomForestRegressor(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

print("\nModel Training Completed!")

# ==================================================
# Prediction
# ==================================================

y_pred = model.predict(X_test)

# ==================================================
# Evaluation
# ==================================================

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = mse ** 0.5
r2 = r2_score(y_test, y_pred)

print("\nMODEL PERFORMANCE")
print("-" * 40)

print(f"MAE  : {mae:.2f}")
print(f"MSE  : {mse:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R²   : {r2:.4f}")

# ==================================================
# Save Model
# ==================================================

joblib.dump(model, "model.pkl")

print("\nmodel.pkl Saved Successfully!")

# ==================================================
# Feature Importance
# ==================================================

importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance")
print(importance)

print("\nTraining Completed Successfully!")