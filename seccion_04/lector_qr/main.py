import cv2

# ruta_del_codigo_qr = r'D:\mis_proyectos\udemy\alvaro_chirou\desarrolla_aplicaciones_con_chatgpt_con_proyectos_reales\seccion_04\app\lector_qr\codigo_qr.png'

def leer_qr(ruta_imagen):
  img = cv2.imread(ruta_imagen)

  detector = cv2.QRCodeDetector()
  data, bbox, _ = detector.detectAndDecode(img)

  if data:
    print("✅ QR detectado:")
    print(data)
  else:
    print("❌ No se encontró QR")


if __name__ == "__main__":
  ruta = input("Ruta imagen: ")
  leer_qr(ruta)
