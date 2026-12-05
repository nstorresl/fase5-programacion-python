# Nombre del estudiante: Nicolas Stiven Torres Leon
# Grupo: 213022A_2204
# Programa: Ingeniería en inteligencia artificial y ciencia de datos
# Materia: Fundamentos de programación (213022)
# Problema #1 de la Fase 5 - Evaluación Final POA
# Clasificación del nivel de compromiso de las sesiones de clientes

DURACION_ALTA = 180   
CLICS_ALTO = 8        
DURACION_BAJA = 60    
CLICS_BAJO = 3        

SESIONES = [
    ["C001", 240, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 300, 9],
    ["C006", 90, 4],
]


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión según su duración y sus clics.

    Recibe la duración en segundos y el número de clics (enteros >= 0).
    Devuelve "Alto", "Bajo" o "Medio", o None si algún dato no es válido.
    """
    if type(duracion) is not int or type(clics) is not int:
        return None
    if duracion < 0 or clics < 0:
        return None

    if duracion > DURACION_ALTA and clics > CLICS_ALTO:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz de sesiones y muestra el informe de compromiso.

    Recibe una matriz (lista de listas) con [ID, duración, clics] por fila.
    Imprime el ID y la clasificación de cada sesión y un resumen final.
    """
    if len(matriz) == 0:
        print("No hay sesiones registradas.")
        return

    total_alto = 0
    total_medio = 0
    total_bajo = 0

    print("=" * 45)
    print("   INFORME DE COMPROMISO DE LAS SESIONES")
    print("=" * 45)
    print(f"{'ID Cliente':<12}{'Duración':>10}{'Clics':>8}   Compromiso")
    print("-" * 45)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        if clasificacion is None:
            print(f"{id_cliente:<12}Datos no válidos, se omite la sesión.")
            continue

        if clasificacion == "Alto":
            total_alto += 1
        elif clasificacion == "Medio":
            total_medio += 1
        else:
            total_bajo += 1

        print(f"{id_cliente:<12}{duracion:>8} s{clics:>8}   {clasificacion}")

    print("-" * 45)
    print(f"Sesiones con compromiso Alto:  {total_alto}")
    print(f"Sesiones con compromiso Medio: {total_medio}")
    print(f"Sesiones con compromiso Bajo:  {total_bajo}")


if __name__ == "__main__":
    mostrar_informe(SESIONES)
