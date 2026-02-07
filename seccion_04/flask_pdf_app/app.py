from flask import Flask, render_template, request, send_file
from fpdf import FPDF
from io import BytesIO

app = Flask(__name__)


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/generar_pdf", methods=["POST"])
def generar_pdf():
  nombre = request.form.get("nombre")
  apellido = request.form.get("apellido")
  edad = request.form.get("edad")
  telefono = request.form.get("telefono")

  # =====================
  # CREAR PDF
  # =====================

  pdf = FPDF()
  pdf.add_page()

  pdf.set_font("Arial", size=14)

  pdf.cell(0, 10, "Datos Personales", ln=True)

  pdf.ln(10)

  pdf.cell(0, 10, f"Nombre: {nombre}", ln=True)
  pdf.cell(0, 10, f"Apellido: {apellido}", ln=True)
  pdf.cell(0, 10, f"Edad: {edad}", ln=True)
  pdf.cell(0, 10, f"Telefono: {telefono}", ln=True)

  # Guardar en memoria
  pdf_bytes = pdf.output(dest="S").encode("latin-1")

  buffer = BytesIO(pdf_bytes)
  buffer.seek(0)

  return send_file(
    buffer,
    as_attachment=True,
    download_name="datos_usuario.pdf",
    mimetype="application/pdf"
  )


if __name__ == "__main__":
  app.run(debug=True)
