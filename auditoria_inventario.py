# ============================================================
#   FUNDAMENTOS DE PROGRAMACIÓN - UNAD (213022)
#   Fase 5 - Evaluación Final POA
#   Problema 3: Auditoría de inventario y reabastecimiento
#   Estudiante: Jose Castro
#   Paradigma: Estructurado | Lenguaje: Python
# ============================================================


# ----------------------------------------------------------
# MÓDULO (FUNCIÓN): calcular_pedido
# Recibe el stock actual y el stock mínimo de un artículo.
# Retorna la cantidad exacta que debe pedirse.
# ----------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# ----------------------------------------------------------
# DATOS INICIALES: Matriz de inventario
# Formato: [Código, Nombre, Stock Actual, Stock Mínimo]
# ----------------------------------------------------------
inventario = [
    ["A001", "Resma de papel carta",      8,  20],
    ["A002", "Tóner para impresora",       3,   5],
    ["A003", "Marcadores permanentes",    15,  10],
    ["A004", "Carpetas archivadoras",      0,  12],
    ["A005", "Bolígrafos azules (caja)",   6,   6],
    ["A006", "Cinta adhesiva",             2,   8],
    ["A007", "Papel periódico (rollo)",   25,  15],
]


# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------
def main():
    print("=" * 58)
    print("   SISTEMA DE AUDITORÍA DE INVENTARIO")
    print("   Informe de reabastecimiento de artículos")
    print("=" * 58)
    print()

    # Encabezado del informe
    print(f"{'Artículo':<30} {'Stock':>6} {'Mínimo':>7} {'A pedir':>8}  Estado")
    print("-" * 58)

    articulos_a_pedir = []

    # Recorrer cada fila de la matriz
    for fila in inventario:
        codigo       = fila[0]
        nombre       = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        # Llamar al módulo para calcular la cantidad a pedir
        cantidad = calcular_pedido(stock_actual, stock_minimo)

        if cantidad > 0:
            estado = "⚠ PEDIR"
            articulos_a_pedir.append((nombre, cantidad))
        else:
            estado = "✓ OK"

        print(f"{nombre:<30} {stock_actual:>6} {stock_minimo:>7} {cantidad:>8}  {estado}")

    print("-" * 58)
    print()

    # Resumen del pedido
    print("=" * 58)
    print("   LISTA DE PEDIDOS A REALIZAR")
    print("=" * 58)

    if articulos_a_pedir:
        for nombre, cantidad in articulos_a_pedir:
            print(f"  • {nombre}: {cantidad} unidad(es)")
    else:
        print("  No se requieren pedidos. Inventario en orden.")

    print()
    print("=" * 58)
    print(f"  Total de artículos auditados : {len(inventario)}")
    print(f"  Artículos que requieren pedido: {len(articulos_a_pedir)}")
    print("=" * 58)


# Punto de entrada
main()
