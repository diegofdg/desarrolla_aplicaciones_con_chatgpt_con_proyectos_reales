def calcular_precio(producto:str , cantidad:int) -> float:
  '''
  Calcula el precio total de un producto en función de la cantidad y el precio unitario.

  Parámetros:
  producto (str): El nombre del producto.
  cantidad (int): La cantidad de productos a comprar.

  Retorna:
  float: El precio total de los productos, incluyendo impuestos.
         Retorna None si el producto no está disponible. 
  '''
  precio_unitario = 0
  if producto == 'Manzanas':
    precio_unitario = 2.5
  elif producto == 'Naranjas':
    precio_unitario = 3
  elif producto == 'Platanos':
    precio_unitario = 2
  else:
    # Devuelve None si el producto no está disponible.
    return None
  
  if cantidad == 0:
    # Devuelve None si la cantidad no es positiva.
    return None

  subtotal = precio_unitario * cantidad
  impuestos = subtotal * 0.18
  total = subtotal + impuestos

  # Redondea el precio total a dos decimales.
  return round(total, 2)

def main():
  # Ejemplo de uso
  producto = "Manzanas"
  cantidad = 3
  total = calcular_precio(producto, cantidad)

  if total is None:
    print('Producto no disponible')
  else:
    print('El precio total es:', total)

if __name__ == '__main__':
  main()