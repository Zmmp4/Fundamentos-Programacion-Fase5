# Fundamentos de Programación - Fase 5
# Problema 3: Reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    # Solo se solicitan unidades cuando el stock es insuficiente.
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Cada fila contiene: código, nombre, stock actual y stock mínimo.
inventario = [
    [101, "Cuadernos", 8, 20],
    [102, "Lápices", 30, 20],
    [103, "Borradores", 10, 10],
    [104, "Marcadores", 0, 15],
    [105, "Reglas", 12, 18]
]

print("INFORME DE REABASTECIMIENTO")
print("-" * 45)
print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
print("-" * 45)

# Se recorre la matriz y se calcula el pedido de cada artículo.
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
    print(f"{nombre:<20}{cantidad:>20}")
