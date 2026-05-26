# Matriz de artículos
articulos = [
    ["A001", "Fertilizante", 15, 30],
    ["A002", "Semillas de maíz", 50, 40],
    ["A003", "Pesticida", 8, 20],
    ["A004", "Abono orgánico", 25, 25],
    ["A005", "Herramientas de riego", 5, 12]
]

# Función para calcular cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar lista de pedidos
print("LISTA DE PEDIDOS")
print("-" * 30)

for articulo in articulos:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad)
    print("-" * 30)