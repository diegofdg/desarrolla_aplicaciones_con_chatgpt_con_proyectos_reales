PRECIO_PRODUCTOS = {
  'Manzanas': 2.5,
  'Naranjas': 3,
  'Platanos': 2
}

IMPUESTO = 0.18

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

  precio_unitario = PRECIO_PRODUCTOS.get(producto)
  if not precio_unitario or cantidad == 0:
    return None
  
  subtotal = precio_unitario * cantidad
  impuestos = subtotal * IMPUESTO
  total = subtotal + impuestos

  # Redondea el precio total a dos decimales.
  return round(total, 2)