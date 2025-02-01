import os
import cv2

BASE_DIR = os.path.dirname(__file__)

# ==========================
# CARGAR MODELO DE ROSTROS
# ==========================
face_cascade = cv2.CascadeClassifier(
  cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


# ==========================
# CARGAR IMAGEN
# ==========================

ruta_imagen = os.path.join(BASE_DIR, "foto.jpg")

imagen = cv2.imread(ruta_imagen)
print(imagen)

# Convertir a escala de grises
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

# ==========================
# DETECCION DE ROSTROS
# ==========================
rostros = face_cascade.detectMultiScale(
  gris,
  scaleFactor=1.3,
  minNeighbors=5,
  minSize=(30, 30)
)

print(f"Rostros detectados: {len(rostros)}")

# ==========================
# DIBUJAR RECTANGULOS
# ==========================
for (x, y, w, h) in rostros:
    cv2.rectangle(
        imagen,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

# ==========================
# MOSTRAR RESULTADO
# ==========================
cv2.imshow("Deteccion de Rostros", imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
