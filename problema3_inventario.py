# Fase 5 - Evaluación Final POA (Fundamentos de Programación - 213022A_2204)
# Estudiante: Johan Rafael Gomez Ubarnes
# Problema 3: Gestión de Reabastecimiento de Inventario

def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir según el stock actual y el mínimo requerido.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def main():
    # Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico RGB", 8, 15],
        ["ART-002", "Mouse Inalámbrico", 25, 20],
        ["ART-003", "Monitor 24 Pulgadas", 4, 10],
        ["ART-004", "Cable HDMI 2.1", 30, 30],
        ["ART-005", "Diadema Gamer USB", 5, 12],
        ["ART-006", "Base Refrigerante", 14, 10]
    ]

    print("==========================================================")
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("==========================================================")
    print(f"{'CÓDIGO':<10} | {'ARTÍCULO':<24} | {'CANTIDAD A PEDIR'}")
    print("-" * 58)

    # Estructura de repetición para recorrer la matriz
    for fila in inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)
        print(f"{codigo:<10} | {nombre:<24} | {cantidad_pedir} unidades")

    print("==========================================================")

if __name__ == "__main__":
    main()