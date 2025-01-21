import os
import csv

BASE_DIR = os.path.dirname(__file__)
archivo_origen = os.path.join(BASE_DIR, "datos.csv")

# Leyendo línea por línea
with open(archivo_origen, newline="", encoding="utf-8") as archivo:
  lector = csv.reader(archivo)

  for fila in lector:
    print(fila)

# Leyendo como un diccionario
with open(archivo_origen, newline="", encoding="utf-8") as archivo:
  lector = csv.DictReader(archivo)

  for fila in lector:
    print(fila["nombre"], fila["edad"], fila["ciudad"])