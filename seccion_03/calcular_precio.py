def calcular_precio(producto, cantidad):
  precio = 0
  if producto == "Manzanas":
      precio = 2.5
  elif producto == "Naranjas":
      precio = 3
  elif producto == "Platanos":
      precio = 2
  else:
      return "Producto no disponible"
  subtotal = precio * cantidad
  impuestos = subtotal * 0.18
  total = subtotal + impuestos
  print("El precio total es: ", total)

def main():
  producto = "Manzanas"
  cantidad = 3
  calcular_precio(producto, cantidad)

if __name__ == '__main__':
  main()