
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "database.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image TEXT
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    conn = get_db_connection()
    products = conn.execute(
        "SELECT * FROM products ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return render_template("index.html", products=products)


@app.route("/admin", methods=["GET", "POST"])
def admin():
    message = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        price = request.form.get("price", "").strip()
        image = request.form.get("image", "").strip()

        if not name or not price:
            message = "Заполни название и цену товара."
        else:
            try:
                price = float(price)

                if price <= 0:
                    message = "Цена должна быть больше нуля."
                else:
                    conn = get_db_connection()

                    conn.execute("""
                        INSERT INTO products
                        (name, description, price, image)
                        VALUES (?, ?, ?, ?)
                    """, (name, description, price, image))

                    conn.commit()
                    conn.close()

                    return redirect(url_for("admin", added="1"))

            except ValueError:
                message = "Введи корректную цену."

    conn = get_db_connection()
    products = conn.execute(
        "SELECT * FROM products ORDER BY id DESC"
    ).fetchall()
    conn.close()

    if request.args.get("added") == "1":
        message = "Товар успешно добавлен!"

    return render_template(
        "admin.html",
        products=products,
        message=message
    )


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
