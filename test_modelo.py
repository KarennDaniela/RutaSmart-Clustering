import unittest
import tempfile
from pathlib import Path
import numpy as np
from main import cargar_datos, agrupar, VARIABLES

class PruebasAgrupamiento(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.datos = cargar_datos()
        cls.salida, cls.perfiles, cls.evaluacion, cls.k = agrupar(cls.datos)

    def test_datos(self):
        self.assertEqual(len(self.datos),600)
        self.assertFalse(self.datos[VARIABLES].isna().any().any())
        self.assertTrue((self.datos.demora_min >= 0).all())

    def test_sin_etiqueta(self):
        self.assertNotIn('retraso', self.datos.columns)
        self.assertEqual(set(VARIABLES), {'tiempo_programado_min','ocupacion_pct','demora_min'})
        modificados = self.datos.assign(retraso=1)
        salida, _, _, _ = agrupar(modificados)
        np.testing.assert_array_equal(salida.grupo, self.salida.grupo)

    def test_cobertura(self):
        self.assertEqual(len(self.salida),600)
        self.assertEqual(self.salida.grupo.nunique(),self.k)
        self.assertEqual(int(self.perfiles.viajes.sum()),600)
        self.assertFalse(self.salida.grupo.isna().any())

    def test_seleccion_k(self):
        self.assertEqual([e['k'] for e in self.evaluacion],list(range(2,7)))
        self.assertEqual(self.k,max(self.evaluacion,key=lambda e:e['silueta'])['k'])
        self.assertTrue(all(-1 <= e['silueta'] <= 1 for e in self.evaluacion))

    def test_reproducibilidad(self):
        salida, _, _, k = agrupar(self.datos)
        self.assertEqual(k,self.k)
        np.testing.assert_array_equal(salida.grupo,self.salida.grupo)

    def test_rechazo_datos_invalidos(self):
        with tempfile.TemporaryDirectory() as temp:
            ruta = Path(temp)/'invalido.csv'
            self.datos.assign(ocupacion_pct=101).to_csv(ruta,index=False)
            with self.assertRaises(ValueError):
                cargar_datos(ruta)

if __name__ == '__main__':
    unittest.main()
