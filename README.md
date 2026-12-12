# RutaSmart Bogotá Clustering

Actividad de aprendizaje no supervisado. Continuación de RutaSmart Bogotá y RutaSmart ML. Agrupa viajes sintéticos por tiempo programado, ocupación y demora observada mediante K-means. El objetivo es explorar patrones de movilidad, no predecir retrasos futuros.

## Datos

Se reutilizan los 600 viajes sintéticos de la actividad supervisada, eliminando la etiqueta binaria `retraso`. El generador reproducible usa semilla 42. `demora_min` se calcula restando el tiempo programado al observado. Los nombres de estaciones son referencias de la red académica, no evidencia de recorridos reales. Las fuentes oficiales identificadas se describen en el informe; no se incorporaron mediciones oficiales al modelo.

## Ejecución en Windows

Abrir esta carpeta en Visual Studio Code. Se recomienda Python 3.13 (también puede usarse Python 3.11 o 3.12 con las dependencias compatibles).

```powershell
py -3.13 -m pip install -r requirements.txt
py -3.13 main.py
py -3.13 -m unittest test_modelo -v
```

Si las dependencias de RutaSmart ML ya están instaladas, intentar primero ejecutar el programa. En otros sistemas, sustituir `py -3.13` por `python` o `python3` según corresponda. Para regenerar los datos: `py -3.13 generar_datos.py`.

## Metodología

1. Validar los datos y calcular la demora en minutos.
2. Estandarizar las tres variables numéricas con `StandardScaler`.
3. Ajustar K-means para k = 2, 3, 4, 5 y 6, con semilla 42 y 20 inicializaciones.
4. Elegir k mediante el mayor coeficiente de silueta entre los candidatos.
5. Describir los grupos mediante sus tamaños y promedios en unidades originales. Los identificadores se ordenan por demora media; no son etiquetas previas.

## Resultados de referencia

| Grupo | Viajes | Duración programada (min) | Ocupación (%) | Demora (min) |
|---|---:|---:|---:|---:|
| 1 | 291 | 46.84 | 52.55 | 1.89 |
| 2 | 84 | 113.30 | 51.50 | 4.44 |
| 3 | 148 | 47.89 | 80.72 | 12.32 |
| 4 | 77 | 113.17 | 77.30 | 15.55 |

k = 4; silueta = 0.4421. Los seis casos unitarios fueron exitosos en el entorno de generación. La silueta no es exactitud y los grupos no son categorías oficiales. Los resultados pueden variar ligeramente entre versiones de las bibliotecas.

## Archivos

- `datos/viajes.csv`: muestra sin etiqueta objetivo.
- `generar_datos.py`: generador sintético reproducible.
- `main.py`: análisis, agrupamiento, evaluación y gráficos.
- `test_modelo.py`: seis pruebas unitarias.
- `requirements.txt`: dependencias.
- `resultados/`: asignaciones, perfiles, evaluación de k, métricas, gráficos y registros de ejecución.
- `documentos/`: descripción de datos e informe de pruebas.

## Video

Pendiente de grabar y publicar. Agregar el enlace accesible aquí.

## Referencias y alcance

- Palma Méndez, J. T. (2008). *Inteligencia artificial: métodos, técnicas y aplicaciones*. McGraw-Hill España. Cap. 16 (lectura indicada por el docente).
- [TransMilenio: validaciones diarias](https://validaciones.datosabiertos.transmilenio.gov.co/validaciones_diarias.html).
- [Datos Abiertos Bogotá: catálogo de TransMilenio](https://datosabiertos.bogota.gov.co/organization/transmilenio?groups=transporte).
- [Scikit-learn: selección de k mediante silueta](https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html).

Proyecto académico exploratorio, no herramienta operacional. Material inicial preparado con asistencia de IA; los integrantes deben revisar, ejecutar y documentar sus aportes efectivos conforme a las reglas del curso.


## Asignacion personalizada de viajes

El sistema permite ingresar las caracteristicas de
un viaje y determinar a cual de los cuatro grupos
identificados mediante K-means pertenece.

Para ejecutar esta funcionalidad:

```bash
py -3.13 asignacion.py
```

El usuario debe ingresar:

- Tiempo programado del viaje.
- Porcentaje de ocupacion.
- Demora observada en minutos.

El sistema asigna el viaje al grupo cuyo centroide
se encuentra mas cercano en el espacio estandarizado.

## Pruebas automatizadas adicionales

Se incorporaron cuatro pruebas adicionales para
comprobar la asignacion de grupos y la validacion
de los datos ingresados.

Para ejecutar todas las pruebas:

```bash
py -3.13 -m unittest test_modelo test_asignacion -v
```

Resultados obtenidos:

- 10 pruebas ejecutadas.
- 10 pruebas exitosas.
- 0 errores.
- 0 fallos.

