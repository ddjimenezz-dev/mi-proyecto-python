matriz = []

for i in range(5):
    fila = []
    matriz.append(fila)

for i in range(5):
    for j in range(5):
        matriz[i].append(0)

print("INGRESA LOS NUMEROS PARA LA MATRIZ")
print("Tienes que ingresar 25 numeros (5 filas x 5 columnas)")
print()

for i in range(5):
    for j in range(5):
        numero = input("Ingresa un numero para la posicion [" + str(i) + "][" + str(j) + "]: ")
        matriz[i][j] = numero

print()
print("ESTA ES TU MATRIZ:")
print()

for i in range(5):
    for j in range(5):
        print(matriz[i][j], end=" ")
    print()
    
