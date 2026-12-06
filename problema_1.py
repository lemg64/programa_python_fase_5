# Fundamentos de Programación - Fase 5
# Problema 1: Nivel de compromiso de clientes

# Matriz de sesiones
# Estructura: ID del cliente, duración y clics

sesiones = [
    [101, 240, 12],
    [102, 120, 5],
    [103, 45, 6],
    [104, 200, 2],
    [105, 180, 8],
    [106, 60, 3],
    [107, 181, 9]
]


# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Procedimiento para generar el informe
def generar_informe(sesiones):
    print("=" * 60)
    print("INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 60)
    print(f"{'ID Cliente':<12}{'Duracion (s)':<15}"
          f"{'Clics':<10}{'Compromiso':<15}")
    print("-" * 60)

    # Recorrer cada fila de la matriz
    for sesion in sesiones:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        compromiso = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<12}{duracion:<15}"
              f"{clics:<10}{compromiso:<15}")

    print("-" * 60)
    print("Total de sesiones evaluadas:", len(sesiones))


# Ejecución del programa
if __name__ == "__main__":
    generar_informe(sesiones)

input("\nPresione Enter para salir...")