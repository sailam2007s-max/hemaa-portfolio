
from flask import Flask, render_template, request, redirect, flash
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = "hemaa_portfolio_secret_key"


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD", ""),
        database="hemaa_portfolio"
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill in all the fields.")
        return redirect("/#contact")

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO contact_messages (name, email, message)
            VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, email, message))
        connection.commit()

        cursor.close()
        connection.close()

        flash("Your message has been submitted successfully!")

    except mysql.connector.Error as error:
        print("Database error:", error)
        flash("Sorry, something went wrong. Please try again.")

    return redirect("/#contact")


if __name__ == "__main__":
    app.run(debug=True)
