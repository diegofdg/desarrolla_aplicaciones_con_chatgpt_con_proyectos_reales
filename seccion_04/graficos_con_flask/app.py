import os
from flask import Flask, Response, render_template
import pandas as pd
import matplotlib

# IMPORTANTE para servidores Flask
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from io import BytesIO

app = Flask(__name__)

# ============================
# LEER DATOS DESDE CSV
# ============================
BASE_DIR = os.path.dirname(__file__)
archivo_csv = os.path.join(BASE_DIR, "data\inflacion_argentina.csv")
df = pd.read_csv(archivo_csv)

# ============================
# RUTAS
# ============================

@app.route("/")
def index():
  return render_template("index.html")


@app.route("/grafico")
def grafico():

  plt.figure()

  plt.plot(df["anio"], df["inflacion"], marker="o")

  plt.title("Inflación Argentina")
  plt.xlabel("Año")
  plt.ylabel("Inflación %")

  img = BytesIO()
  plt.savefig(img, format="png")
  plt.close()

  img.seek(0)

  return Response(
    img.getvalue(),
    mimetype="image/png"
  )


if __name__ == "__main__":
  app.run(debug=True)
