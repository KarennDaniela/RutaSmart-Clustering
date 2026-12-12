"""Genera observaciones sintéticas reproducibles; no son datos oficiales."""
from pathlib import Path
import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
PERFILES = [
    ('Portal Norte','Portal Sur',59,0),
    ('Portal Sur','Portal Norte',59,0),
    ('Portal Norte','Universidades',46,0),
    ('Universidades','Portal Norte',46,0),
    ('Portal El Dorado','Universidades',37,0),
    ('Universidades','Portal El Dorado',37,0),
    ('Portal Sur','Universidades',105,1),
    ('Ricaurte','Portal El Dorado',122,2),
]

def generar(n=600, semilla=42):
    rng = np.random.default_rng(semilla)
    filas = []
    for i in range(n):
        origen,destino,programado,transbordos = PERFILES[rng.integers(len(PERFILES))]
        hora = int(rng.integers(5,23))
        pico = int(6 <= hora <= 9 or 16 <= hora <= 19)
        lluvia = int(rng.random() < .30)
        ocupacion = int(np.clip(round(rng.normal(55+22*pico,15)),10,100))
        # Proceso generador con variabilidad aleatoria en la demora.
        exceso = max(0, round(-5 + 8*pico + 5*lluvia + .15*(ocupacion-40)
                              + 2.5*transbordos + .025*programado + rng.normal(0,4)))
        real = programado + exceso
        filas.append((f'V{i+1:04d}',origen,destino,hora,programado,transbordos,
                      ocupacion,lluvia,real))
    return pd.DataFrame(filas, columns=['id_viaje','origen','destino','hora',
        'tiempo_programado_min','transbordos','ocupacion_pct','lluvia',
        'tiempo_observado_min'])

if __name__ == '__main__':
    salida = BASE/'datos'/'viajes.csv'
    salida.parent.mkdir(exist_ok=True)
    generar().to_csv(salida,index=False,encoding='utf-8')
    print(f'600 viajes sinteticos guardados en {salida.name}')
