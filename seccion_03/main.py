from precios import calcular_precio, PRECIO_PRODUCTOS

def main():
  try:
    # Pedir nombre del producto por teclado
    producto = input('Introduce el nombre del producto: ')
    # Verificar si el producto está disponible
    if producto not in PRECIO_PRODUCTOS:
      print('Producto no disponible')
      return
    
    # Pedir cantidad por teclado
    cantidad = int(input(f'Introduce la cantidad de {producto} a comprar: '))
    # Verificar que la cantidad sea positiva
    if cantidad <= 0:
      print('Cantidad no válida')
      return
    
    # Calcular precio y mostrar resultado
    total = calcular_precio(producto, cantidad)

    if total is None:
      print('Error en el calculo del precio')
    else:
      print(f'El precio total de {cantidad} {producto} es: {total} dólares')
      
  except ValueError:
    print('Error: la cantidad debe ser un número entero')
  
  except Exception as e:
    print(f'Error: {e}')

if __name__ == '__main__':
  main()