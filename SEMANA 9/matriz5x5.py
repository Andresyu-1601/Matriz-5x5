# matriz5x5.py

# Inicializar matriz de 5x5 con ceros
matriz = [[0 for _ in range(5)] for _ in range(5)]

# Lectura de datos mediante bucles anidados
for i in range(5):
    for j in range(5):
        valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
        matriz[i][j] = valor

# Impresión de la matriz ordenada
print("\nMatriz ingresada:")
for i in range(5):
    for j in range(5):
        print(matriz[i][j], end="\t")
    print()