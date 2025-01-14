def division(p1, p2):
  '''
  Función que toma dos argumentos numéricos 'p1' y 'p2' y devuelve el resultado de la división entre 'p1' y 'p2'.
  Si 'p2' es cero la función maneja la excepción 'ZeroDivisionError' y muestra un mensaje de error en la consola.
  Si el usuario proporciona valores no numéricos para 'p1' o 'p2', la función maneja la excepcion 'ValueError' de error en la consola.
  La función está en un bucle 'while true' que continua solicitando al usuario los valores para 'p1' y 'p2' hasta que se proporcionen valores correctos.

  Args:
  p1: (float o str): El primer número que se usará en la división.
  p2: (float o str): El segundo número que se usará en la división.

  Returns:
  float: El resultado de la división entre 'p1' y 'p2'.
  '''
  
  num1 = float(p1)
  num2 = float(p2)
  resultado = num1 / num2
  return resultado

while True:
  try:    
    p1 = input('Ingrese el primer número: ')
    p2 = input('Ingrese el segundo número: ')

    resultado = division(p1, p2)

    print('El resultado de la división es:', resultado)
    break

  except ZeroDivisionError:
    print('No se puede dividir por cero')
    
  except ValueError:
    print('Error: se deben ingresar dos números válidos')