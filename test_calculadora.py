import unittest
import calculadora as c

class Pruebas(unittest.TestCase):
    pass

    def test_suma(self):
        self.assertAlmostEqual(c.suma(2.5, -1), 1.5)
