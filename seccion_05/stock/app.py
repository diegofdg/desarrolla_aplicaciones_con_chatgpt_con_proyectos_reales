import os
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

BASE_DIR = os.path.dirname(__file__)



app = Flask(__name__)
DB = os.path.join(BASE_DIR, "database.db")
#DB = "database.db"


# ==========================
# DB
# ==========================

def get_db():
    return sqlite3.connect(DB)


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ==========================
# RUTAS
# ==========================

@app.route("/")
def index():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    conn.close()

    return render_template("index.html", productos=productos)


@app.route("/agregar", methods=["POST"])
def agregar():

    nombre = request.form["nombre"]
    cantidad = request.form["cantidad"]
    precio = request.form["precio"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO productos(nombre,cantidad,precio) VALUES(?,?,?)",
        (nombre, cantidad, precio)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


@app.route("/eliminar/<int:id>")
def eliminar(id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM productos WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("index"))


@app.route("/reporte")
def reporte():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*),
               SUM(cantidad),
               SUM(precio*cantidad)
        FROM productos
    """)

    total_productos, total_stock, valor_total = cursor.fetchone()

    conn.close()

    return render_template(
        "reporte.html",
        total_productos=total_productos or 0,
        total_stock=total_stock or 0,
        valor_total=valor_total or 0
    )


if __name__ == "__main__":
    app.run(debug=True)
