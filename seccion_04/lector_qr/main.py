import os
import cv2

BASE_DIR = os.path.dirname(__file__)

# Archivo de entrada para el código qr
ruta_imagen = os.path.join(BASE_DIR, "codigo_qr.png")

def leer_qr():
  img = cv2.imread(ruta_imagen)

  detector = cv2.QRCodeDetector()
  data, bbox, _ = detector.detectAndDecode(img)

  if data:
    print("✅ QR detectado:")
    print(data)
  else:
    print("❌ No se encontró QR")


if __name__ == "__main__":
  leer_qr()
