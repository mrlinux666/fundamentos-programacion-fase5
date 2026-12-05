"""
Universidad Nacional Abierta y a Distancia (UNAD)
Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
Programa: Ingeniería de Sistemas
Curso: Fundamentos de Programación - Código: 213022 (213022A_2204)
Actividad: Fase 5 - Evaluación Final POA
Estudiante: Gustavo Adolfo Fernández Burgos
Problema seleccionado: Problema 3 (Gestión de reabastecimiento de inventario)
"""


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a pedir para un artículo según su stock actual
    y su stock mínimo requerido.

    Args:
        stock_actual (int): Cantidad disponible actualmente en inventario.
        stock_minimo (int): Cantidad mínima requerida en inventario.

    Returns:
        int: Cantidad exacta a solicitar (stock_minimo - stock_actual si
             stock_actual < stock_minimo; de lo contrario, 0).
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula las unidades a pedir por artículo
    mediante la función calcular_cantidad_pedir() e imprime el informe final.

    Args:
        matriz_inventario (list): Lista de listas con el formato:
            [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    """
    print("=" * 72)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO - PROBLEMA 3")
    print("=" * 72)
    print(f"{'CÓDIGO':<10} | {'ARTÍCULO':<30} | {'A PEDIR':>10} | {'ESTADO'}")
    print("-" * 72)

    total_articulos_pedir = 0
    total_unidades_pedir = 0

    # Estructura repetitiva para recorrer cada fila de la matriz
    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            estado = "Reabastecer"
            total_articulos_pedir += 1
            total_unidades_pedir += cantidad_pedir
        else:
            estado = "Stock óptimo"

        print(f"{codigo:<10} | {nombre:<30} | {cantidad_pedir:>10} | {estado}")

    print("-" * 72)
    print(f"Total de referencias a reabastecer : {total_articulos_pedir}")
    print(f"Total de unidades a solicitar      : {total_unidades_pedir}")
    print("=" * 72)


def main():
    # Matriz de inventario con al menos 5 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 8, 15],
        ["ART-002", "Mouse Óptico Inalámbrico", 25, 20],
        ["ART-003", "Monitor LED 24 Pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2.0 (2m)", 30, 30],
        ["ART-005", "Disco Duro SSD 1TB", 6, 12],
        ["ART-006", "Memoria RAM DDR4 16GB", 18, 15],
    ]

    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
