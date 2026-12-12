
import numpy as np
from sklearn.preprocessing import StandardScaler
from main import cargar_datos, agrupar, VARIABLES


def asignar_grupo(tiempo, ocupacion, demora):

    if not 1 <= tiempo <= 300:
        raise ValueError("Tiempo programado invalido")

    if not 0 <= ocupacion <= 100:
        raise ValueError("Ocupacion invalida")

    if not 0 <= demora <= 300:
        raise ValueError("Demora invalida")

    datos = cargar_datos()
    _, perfiles, _, _ = agrupar(datos)

    escalador = StandardScaler()
    escalador.fit(datos[VARIABLES].to_numpy())

    centros = escalador.transform(
        perfiles[VARIABLES].to_numpy()
    )

    viaje = escalador.transform(
        [[tiempo, ocupacion, demora]]
    )

    distancias = np.linalg.norm(
        centros - viaje, axis=1
    )

    posicion = np.argmin(distancias)

    return int(perfiles.index[posicion])


def iniciar():

    print("\n=== RUTASMART CLUSTERING ===")
    print("Asignacion personalizada de viajes")
    print("Simulacion academica\n")

    try:
        tiempo = int(input("Tiempo programado (min): "))
        ocupacion = int(input("Ocupacion (0-100%): "))
        demora = int(input("Demora observada (min): "))

        grupo = asignar_grupo(tiempo, ocupacion, demora)

        print("\n=== RESULTADO ===")
        print(f"Grupo asignado: {grupo}")

    except ValueError as error:
        print(f"Datos invalidos: {error}")


if __name__ == "__main__":
    iniciar()
