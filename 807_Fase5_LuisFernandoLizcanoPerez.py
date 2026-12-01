# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Fase 5 – Evaluación Final POA
# Problema 3: Reabastecimiento de inventario
# Estudiante: Luis Fernando Lizcano Pérez
# Grupo: 807


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


inventario = [
    ["A001", "Teclado", 3, 10],
    ["A002", "Mouse", 12, 8],
    ["A003", "Monitor", 5, 5],
    ["A004", "Cable HDMI", 0, 6],
    ["A005", "Memoria USB", 9, 12],
]

print("Reporte de reabastecimiento")

for codigo, nombre, stock_actual, stock_minimo in inventario:
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
    print(f"{nombre}: {cantidad} unidades a pedir")