"""
Fase 5 – Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 1: Evaluación del nivel de compromiso de sesiones de clientes

Formato de cada fila de la matriz:
[ID del Cliente, Duración de la sesión (en segundos), Número de clics]
"""

def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión:
    - Alto: duración > 180 segundos Y clics > 8.
    - Bajo: duración < 60 segundos O clics < 3.
    - Medio: cualquier otro caso.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(sesiones):
    """Muestra el ID del cliente y su clasificación final."""
    print("\nINFORME DE NIVEL DE COMPROMISO DE SESIONES")
    print("-" * 49)
    print(f'{"ID del cliente":<18}{"Duración (s)":>14}{"Clics":>8}{"Nivel":>10}')
    print("-" * 49)

    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<18}{duracion:>14}{clics:>8}{nivel:>10}")

    print("-" * 49)


def main():
    # Matriz de ejemplo con seis sesiones de clientes.
    sesiones = [
        ["CLI001", 240, 12],  # Alto: cumple ambas condiciones.
        ["CLI002", 45, 5],    # Bajo: duración menor de 60.
        ["CLI003", 120, 2],   # Bajo: menos de 3 clics.
        ["CLI004", 150, 6],   # Medio: no cumple Alto ni Bajo.
        ["CLI005", 180, 8],   # Medio: los límites son estrictos.
        ["CLI006", 60, 3],    # Medio: no es menor que los límites.
    ]

    generar_informe(sesiones)


if __name__ == "__main__":
    main()
