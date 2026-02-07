import os
import qrcode

BASE_DIR = os.path.dirname(__file__)

# Archivo de salida para el código qr
archivo = os.path.join(BASE_DIR, "codigo_qr.png")

def generar_qr(texto, archivo_salida=archivo):
    """
    Genera un código QR a partir de un texto o URL.

    Args:
        texto (str): Texto o URL a convertir en QR
        archivo_salida (str): Nombre del archivo imagen
    """

    # Crear objeto QR
    qr = qrcode.QRCode(
        version=1,  # tamaño del QR (1 pequeño - 40 grande)
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,  # tamaño de cada cuadrado
        border=4,  # borde blanco
    )

    # Agregar datos
    qr.add_data(texto)
    qr.make(fit=True)

    # Crear imagen
    imagen = qr.make_image(fill_color="black", back_color="white")

    # Guardar archivo
    imagen.save(archivo_salida)

    print(f"✅ QR generado correctamente: {archivo_salida}")


# ========================
# EJECUCIÓN
# ========================

if __name__ == "__main__":
    entrada = input("Ingrese texto o URL: ")
    generar_qr(entrada)
