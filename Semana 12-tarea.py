# Crear matriz 3x4
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

print("Ingrese fila (0 a 2):")
f = int(input())

print("Ingrese columna (0 a 3):")
c = int(input())

# Reservar asiento
asientos[f][c] = 1

print("Estado de la sala:")

# Mostrar la matriz
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()