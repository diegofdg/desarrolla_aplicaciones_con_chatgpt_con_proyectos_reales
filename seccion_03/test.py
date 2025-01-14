import unittest
from funcion_division import division

class TestDivision(unittest.TestCase):
  def test_division_exitoso(self):
    self.assertAlmostEqual(division(4, 2), 2.0)
    self.assertAlmostEqual(division(0, 5), 0.0)
    self.assertAlmostEqual(division(-1, 1), -1.0)
  
  def test_division_por_cero(self):
    with self.assertRaises(ZeroDivisionError):
      division(3, 0)
  
  def test_division_con_argumentos_invalidos(self):
    with self.assertRaises(ValueError):
      division('a', 'b')
    with self.assertRaises(ValueError):
      division(3, 'b')
    with self.assertRaises(ValueError):
      division('a', 3)

if __name__ == '__main__':
  unittest.main()