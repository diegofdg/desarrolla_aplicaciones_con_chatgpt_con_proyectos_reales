import cv2
import os

# ==========================
# CARGAR CLASIFICADOR
# ==========================

BASE_DIR = os.path.dirname(__file__)

ruta_cascade = os.path.join(
    BASE_DIR,
    "haarcascade_frontalface_default.xml"
)

detector = cv2.CascadeClassifier(ruta_cascade)

# ==========================
# INICIAR WEBCAM
# ==========================

camara = cv2.VideoCapture(0)

if not camara.isOpened():
    print("No se pudo abrir la webcam")
    exit()

print("Webcam iniciada... presiona Q para salir")

# ==========================
# LOOP PRINCIPAL
# ==========================

while True:

    ret, frame = camara.read()

    if not ret:
        print("Error capturando imagen")
        break

    # convertir a gris
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # detectar rostros
    rostros = detector.detectMultiScale(
        gris,
        scaleFactor=1.3,
        minNeighbors=5
    )

    # dibujar rectangulos
    for (x, y, w, h) in rostros:
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    # mostrar video
    cv2.imshow("Detector de Rostros", frame)

    # salir con Q
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ==========================
# LIBERAR RECURSOS
# ==========================

camara.release()
cv2.destroyAllWindows()
