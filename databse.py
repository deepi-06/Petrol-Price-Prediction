import sqlite3
from datetime import datetime

DATABASE_NAME = "petrol_prediction.db"


# ==============================
# Create Database & Table
# ==============================

def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS prediction_history(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            city TEXT,

            state TEXT,

            diesel_price REAL,

            petrol_vat REAL,

            diesel_vat REAL,

            predicted_price REAL,

            prediction_date TEXT

        )

    """)

    conn.commit()

    conn.close()


# ==============================
# Save Prediction
# ==============================

def save_prediction(

        city,

        state,

        diesel_price,

        petrol_vat,

        diesel_vat,

        predicted_price

):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO prediction_history(

            city,

            state,

            diesel_price,

            petrol_vat,

            diesel_vat,

            predicted_price,

            prediction_date

        )

        VALUES(?,?,?,?,?,?,?)

    """,

    (

        city,

        state,

        diesel_price,

        petrol_vat,

        diesel_vat,

        predicted_price,

        datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    ))

    conn.commit()

    conn.close()


# ==============================
# Fetch Prediction History
# ==============================

def get_history():

    conn = sqlite3.connect(DATABASE_NAME)

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

        SELECT *

        FROM prediction_history

        ORDER BY id DESC

    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# ==============================
# Delete History
# ==============================

def clear_history():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        DELETE FROM prediction_history

    """)

    conn.commit()

    conn.close()


# ==============================
# Total Predictions
# ==============================

def total_predictions():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""

        SELECT COUNT(*)

        FROM prediction_history

    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


# ==============================
# Test
# ==============================

if __name__ == "__main__":

    create_database()

    print("Database Created Successfully")