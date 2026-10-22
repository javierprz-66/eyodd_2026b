from array import array as arr

# Paramestros de mi cuadricula
rows = 8
columns = 2 * rows - 1

# Creando la reticula 2D
matrix = []
# Construyendo el grid
for rows in range(rows):
    new_row = arr("i", [0] * columns)
    matrix.append(new_row)

#Validando la construccion del Grid
print(f"Cantidad de filas: {len(matrix)}")
print(f"Cantidad de Columnas: {len(matrix[0])}")