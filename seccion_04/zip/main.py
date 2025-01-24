import os
import zipfile

BASE_DIR = os.path.dirname(__file__)

# Nombre del archivo ZIP que vamos a crear
archivo_zip = os.path.join(BASE_DIR, "archivo.zip")

# Creamos un objeto ZipFile
mi_zip = zipfile.ZipFile(archivo_zip, mode='w')

# Agregamos archivos al archivo ZIP
mi_zip.write(BASE_DIR + r'\archivo1.txt')
mi_zip.write(BASE_DIR + r'\archivo2.txt')
mi_zip.write(BASE_DIR + r'\archivo3.txt')

# Escribimos sobre el contenido de archivo1.txt
mi_zip.writestr(BASE_DIR + r'\archivo1.txt', 'Hola Mundo')

# Cerramos el objeto ZipFile
mi_zip.close()

print("✅ ZIP creado correctamente")
