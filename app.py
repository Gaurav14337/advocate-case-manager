from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


def create_table():
    conn = sqlite3.connect("database/case_database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_number TEXT,
        party_name TEXT,
        court_name TEXT,
        next_date TEXT
    )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/add_case", methods=["GET", "POST"])
def add_case():

    if request.method == "POST":

        case_number = request.form["case_number"]
        party_name = request.form["party_name"]
        court_name = request.form["court_name"]
        next_date = request.form["next_date"]

        conn = sqlite3.connect("database/case_database.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO cases (case_number, party_name, court_name, next_date) VALUES (?, ?, ?, ?)",
            (case_number, party_name, court_name, next_date)
        )

        conn.commit()
        conn.close()

    return render_template("add_case.html")


@app.route("/case_list")
def case_list():

    conn = sqlite3.connect("database/case_database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM cases")
    cases = cursor.fetchall()

    conn.close()

    return render_template("case_list.html", cases=cases)


create_table()


if __name__ == "__main__":
    app.run(debug=True)