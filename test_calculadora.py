import unittest
import calculadora as c

class Pruebas(unittest.TestCase):
    pass

    def test_suma(self):
        self.assertAlmostEqual(c.suma(2.5, -1), 1.5)

    def test_resta(self):
        self.assertAlmostEqual(c.resta(2, 3.5), -1.5)

    def test_multiplicacion(self):
        self.assertAlmostEqual(c.multiplicacion(-2, 1.5), -3)

    def test_division(self):
        self.assertAlmostEqual(c.division(5, 2), 2.5)
        with self.assertRaises(ZeroDivisionError):
            c.division(1, 0)

    def test_raiz(self):
        for x, esperado in [(0, 0), (2, 1.41421356237),
                            (0.25, 0.5), (100, 10)]:
            self.assertLess(abs(c.raiz(x)-esperado), 1e-3)
        with self.assertRaises(ValueError):
            c.raiz(-1)

    def test_exponencial(self):
        for x, esperado in [(0, 1), (1, 2.71828182846),
                            (-2, 0.13533528324), (5, 148.413159103)]:
            self.assertLess(abs(c.exponencial(x)-esperado), 1e-3)
