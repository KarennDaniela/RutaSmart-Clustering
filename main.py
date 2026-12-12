"""Agrupamiento exploratorio de viajes sintéticos con K-means."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score
from threadpoolctl import threadpool_limits

BASE = Path(__file__).resolve().parent
VARIABLES = ['tiempo_programado_min', 'ocupacion_pct', 'demora_min']

def cargar_datos(ruta=BASE/'datos'/'viajes.csv'):
    df = pd.read_csv(ruta)
    requeridas = ['id_viaje', 'tiempo_programado_min', 'ocupacion_pct', 'tiempo_observado_min']
    if not set(requeridas).issubset(df.columns):
        raise ValueError('Faltan columnas requeridas')
    if df[requeridas].isna().any().any() or df.id_viaje.duplicated().any():
        raise ValueError('Hay datos faltantes o identificadores repetidos')
    df['demora_min'] = df.tiempo_observado_min - df.tiempo_programado_min
    if not np.isfinite(df[VARIABLES].to_numpy()).all() or not df.ocupacion_pct.between(0,100).all() or (df.demora_min < 0).any() or (df.tiempo_programado_min <= 0).any():
        raise ValueError('Valores fuera de rango')
    return df

def agrupar(df):
    """Selecciona k entre 2 y 6 con mayor silueta; no usa etiquetas."""
    x = df[VARIABLES].to_numpy()
    escalador = StandardScaler()
    z = escalador.fit_transform(x)
    evaluacion, modelos = [], {}
    with threadpool_limits(limits=1):
        for k in range(2,7):
            modelo = KMeans(n_clusters=k, n_init=20, random_state=42)
            etiquetas = modelo.fit_predict(z)
            if len(set(etiquetas)) != k:
                raise ValueError('No se obtuvieron los grupos solicitados')
            evaluacion.append({'k': k, 'inercia': float(modelo.inertia_), 'silueta': float(silhouette_score(z, etiquetas))})
            modelos[k] = modelo
    mejor = max(evaluacion, key=lambda m: m['silueta'])['k']
    modelo = modelos[mejor]
    centros = escalador.inverse_transform(modelo.cluster_centers_)
    # Numeración estable por demora media, de menor a mayor.
    orden = np.argsort(centros[:, 2])
    equivalencia = {int(v): i+1 for i,v in enumerate(orden)}
    salida = df.copy()
    salida['grupo'] = [equivalencia[int(v)] for v in modelo.labels_]
    perfiles = salida.groupby('grupo')[VARIABLES].mean()
    perfiles.insert(0, 'viajes', salida.groupby('grupo').size())
    return salida, perfiles, evaluacion, mejor

def ejecutar():
    df = cargar_datos()
    salida, perfiles, evaluacion, mejor = agrupar(df)
    carpeta = BASE/'resultados'; carpeta.mkdir(exist_ok=True)
    salida.to_csv(carpeta/'viajes_agrupados.csv',index=False)
    perfiles.to_csv(carpeta/'perfiles.csv',float_format='%.4f')
    ev = pd.DataFrame(evaluacion)
    ev.to_csv(carpeta/'evaluacion_k.csv',index=False,float_format='%.6f')
    (carpeta/'metricas.json').write_text(json.dumps({'registros':len(df),'k':mejor,'variables':VARIABLES,'evaluacion':evaluacion},indent=2),encoding='utf-8')
    print('RUTASMART BOGOTA | APRENDIZAJE NO SUPERVISADO | DATOS SINTETICOS')
    print(f'Viajes: {len(df)} | Variables: {len(VARIABLES)}')
    print(ev.to_string(index=False,float_format=lambda x:f'{x:.4f}'))
    print(f'K seleccionado: {mejor}')
    print(perfiles.round(2).to_string())
    print('Resultados guardados en resultados/')
    fig, ax = plt.subplots(figsize=(8,4.3))
    ax.plot(ev.k,ev.silueta,marker='o'); ax.scatter([mejor],[ev.loc[ev.k==mejor,'silueta'].iloc[0]],s=95,zorder=3)
    ax.set(xlabel='Número de grupos (k)',ylabel='Coeficiente de silueta',title='Selección del número de grupos'); ax.set_xticks(ev.k); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(carpeta/'seleccion_k.png',dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8,4.7))
    for g, bloque in salida.groupby('grupo'):
        ax.scatter(bloque.ocupacion_pct,bloque.demora_min,s=23,alpha=.60,label=f'Grupo {g}')
    ax.set(xlabel='Ocupación (%)',ylabel='Demora observada (min)',title='Viajes agrupados: proyección en dos variables'); ax.legend(); ax.grid(alpha=.2); fig.tight_layout(); fig.savefig(carpeta/'grupos.png',dpi=160); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7.8,4))
    ax.bar([str(i) for i in perfiles.index], perfiles.viajes); ax.set(xlabel='Grupo',ylabel='Número de viajes',title='Distribución de viajes por grupo'); fig.tight_layout(); fig.savefig(carpeta/'distribucion.png',dpi=160); plt.close(fig)

if __name__ == '__main__':
    ejecutar()
