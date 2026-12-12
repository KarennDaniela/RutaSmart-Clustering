
import unittest
from asignacion import asignar_grupo


class TestAsignacion(unittest.TestCase):

    def test_grupo_correcto(self):
        self.assertEqual(asignar_grupo(48, 81, 12), 3)

    def test_tiempo_invalido(self):
        with self.assertRaises(ValueError):
            asignar_grupo(-10, 80, 12)

    def test_ocupacion_invalida(self):
        with self.assertRaises(ValueError):
            asignar_grupo(48, 120, 12)

    def test_demora_invalida(self):
        with self.assertRaises(ValueError):
            asignar_grupo(48, 80, -5)


if __name__ == "__main__":
    unittest.main()
