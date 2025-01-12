def division(p1, p2):
  try:
    num1 = float(p1)
    num2 = float(p2)
    if num2 == 0:
      raise ZeroDivisionError('No se puede dividir por cero.')
    resultado = num1 / num2
    return resultado
  except ValueError:
    print('Error: se deben ingresar dos números válidos')

p1 = input('Ingrese el primer número: ')
p2 = input('Ingrese el segundo número: ')

resultado = division(p1, p2)
if resultado is not None:
  print('El resultado de la división es:', resultado)