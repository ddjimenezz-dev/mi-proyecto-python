# 0 = asiento libre
# 1 = asiento ocupado
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# Mostrar la sala
print("\n--- CINE ---")
print("Fila 0:", asientos[0])
print("Fila 1:", asientos[1])
print("Fila 2:", asientos[2])

# Pedir la fila
fila = int(input("\nQue fila quieres? (0, 1 o 2): "))

# Pedir la columna
columna = int(input("Que columna quieres? (0, 1, 2 o 3): "))

# Verificar si esta libre
if asientos[fila][columna] == 0:
    # Reservar el asiento
    asientos[fila][columna] = 1
    print("Asiento reservado!")
else:
    print("Este asiento ya esta ocupado!")

# Mostrar la sala despues de reservar
print("\n--- CINE (Actualizado) ---")
print("Fila 0:", asientos[0])
print("Fila 1:", asientos[1])
print("Fila 2:", asientos[2])
