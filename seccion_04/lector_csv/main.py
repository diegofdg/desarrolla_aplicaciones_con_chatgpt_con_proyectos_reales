import os
import csv

BASE_DIR = os.path.dirname(__file__)
archivo_origen = os.path.join(BASE_DIR, "datos.csv")

# Abrir archivo CSV
with open(archivo_origen, newline="", encoding="utf-8") as archivo:
  lector = csv.DictReader(archivo)
  correos = []

  for fila in lector:
    correos.append(fila["correo"])

# Mostrar resultados
print("Correos encontrados:")
for correo in correos:
  print(correo)

# Contar correos
cantidad = len(correos)

print(f"\n🔢 Cantidad total de correos: {cantidad}")