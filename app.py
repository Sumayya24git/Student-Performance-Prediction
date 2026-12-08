
from flask import Flask, render_template, request
import sqlite3
import pandas as pd
import joblib
import os

app = Flask(__name__)

model_path = os.path.join(os.path.dirname(__file__), "student_model.pkl")
model = joblib.load(model_path)


db_path = os.path.join(os.path.dirname(__file__), "student_history.db")

def init_db():
    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            studytime INTEGER,
            G1 INTEGER,
            G2 INTEGER,
            prediction REAL
        )
    """)

    columns = [
        row[1] for row in conn.execute(
            "PRAGMA table_info(predictions)"
        ).fetchall()
    ]

    if "created_at" not in columns:
        conn.execute(
            "ALTER TABLE predictions ADD COLUMN created_at TEXT"
        )

    conn.commit()
    conn.close()

init_db()
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    
    error = None

    if request.method == "POST":
        try:
            studytime = int(request.form["studytime"])
            g1 = int(request.form["G1"])
            g2 = int(request.form["G2"])

            if not (1 <= studytime <= 4):
                error = "Study Time must be between 1 and 4."

            elif not (0 <= g1 <= 20 and 0 <= g2 <= 20):
                error = "Grades must be between 0 and 20."

            else:
                new_student = pd.DataFrame({
                    "studytime": [studytime],
                    "G1": [g1],
                    "G2": [g2]
                })

                prediction = round(max(0, min(20, float(model.predict(new_student)[0]))), 2)

                conn = sqlite3.connect(db_path)
                conn.execute("""INSERT INTO predictions
    (studytime, G1, G2, prediction, created_at)
    VALUES (?, ?, ?, ?, datetime('now', 'localtime'))""",
    (studytime, g1, g2, prediction)

    )
                conn.commit()
                conn.close()

        except (ValueError, KeyError):
            error = "Please enter valid numbers in all fields."



    
    conn = sqlite3.connect(db_path)

    rows = conn.execute(
        "SELECT studytime, G1, G2, prediction, created_at FROM predictions ORDER BY id DESC"
                    ).fetchall()

    conn.close()

    history = []

    for row in rows:
        history.append({
            "studytime": row[0],
            "G1": row[1],
            "G2": row[2],
            "prediction": row[3],
            "created_at": row[4]
        })

    total_predictions = len(history)

    if total_predictions > 0:
        average_prediction = round(
            sum(item["prediction"] for item in history) / total_predictions, 2
        )
    else:
        average_prediction = 0


    return render_template(
        "index.html",
        prediction=prediction,
        history=history,
        total_predictions=total_predictions,
        average_prediction=average_prediction,
        model_score=79.6,
        error=error
    )

if __name__ == "__main__":
    print("Flask App Started")
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
