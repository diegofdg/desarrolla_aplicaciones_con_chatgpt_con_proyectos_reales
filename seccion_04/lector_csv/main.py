import os
import csv
from openpyxl import Workbook

BASE_DIR = os.path.dirname(__file__)

# Archivo de entrada CSV
archivo_csv = os.path.join(BASE_DIR, "datos.csv")

# Archivo de salida Excel
archivo_excel = os.path.join(BASE_DIR, "correos.xlsx")

correos = []

# Leer CSV
with open(archivo_csv, newline="", encoding="utf-8") as archivo:
  lector = csv.DictReader(archivo)
  correos = []

  for fila in lector:
    correos.append(fila["correo"])

# Crear Excel
wb = Workbook()
ws = wb.active
ws.title = "Correos"

# Encabezado
ws.append(["Correo Electrónico"])

# Agregar correos
for correo in correos:
  ws.append([correo])

# Guardar archivo
wb.save(archivo_excel)

print(f"✅ Excel generado correctamente: {archivo_excel}")
print(f"📧 Total de correos guardados: {len(correos)}")