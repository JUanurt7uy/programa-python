"""
=============================================================
 Universidad Nacional Abierta y a Distancia - UNAD
 Curso: Fundamentos de Programación (213022)
 Fase 5 - Evaluación Final POA
 Problema 1: Evaluación del nivel de compromiso de sesiones
 Autor: Juan Carlos Ramirez
 Grupo: 213022_538
=============================================================
"""

# -----------------------------------------------------------
# CONSTANTES DE NEGOCIO (umbrales)
# -----------------------------------------------------------
UMBRAL_DURACION_ALTA = 180   # segundos
UMBRAL_CLICS_ALTO    = 8
UMBRAL_DURACION_BAJA = 60    # segundos
UMBRAL_CLICS_BAJO    = 3

# -----------------------------------------------------------
# DATOS INICIALES: matriz de sesiones
# Formato por fila: [ID Cliente, Duración (s), N° Clics]
# -----------------------------------------------------------
sesiones = [
    ["CLI001", 200, 10],
    ["CLI002", 45,   5],
    ["CLI003", 120,  6],
    ["CLI004", 300,  2],
    ["CLI005", 90,   9],
    ["CLI006", 250, 12],
]

# -----------------------------------------------------------
# FUNCIÓN: clasificar_compromiso
# -----------------------------------------------------------
def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Determina la clasificación de compromiso de una sesión.

    Parámetros:
        duracion (int): duración de la sesión en segundos.
        clics    (int): número de clics realizados.

    Retorna:
        str: "Alto", "Bajo" o "Medio".
    """
    if duracion > UMBRAL_DURACION_ALTA and clics > UMBRAL_CLICS_ALTO:
        return "Alto"
    elif duracion < UMBRAL_DURACION_BAJA or clics < UMBRAL_CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"

# -----------------------------------------------------------
# FUNCIÓN: generar_informe
# Recorre la matriz y muestra el informe en pantalla
# -----------------------------------------------------------
def generar_informe(matriz_sesiones: list) -> None:
    """
    Recorre la matriz de sesiones y muestra en consola
    el ID del cliente junto con su clasificación.
    """
    print("=" * 45)
    print(" INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 45)
    print(f"{'ID Cliente':<15}{'Clasificación':<15}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion   = sesion[1]
        clics      = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{clasificacion:<15}")

    print("=" * 45)

# -----------------------------------------------------------
# FUNCIÓN PRINCIPAL
# -----------------------------------------------------------
def main() -> None:
    """Punto de entrada del programa."""
    generar_informe(sesiones)

# -----------------------------------------------------------
# Ejecución del programa
# -----------------------------------------------------------
if __name__ == "__main__":
    main()