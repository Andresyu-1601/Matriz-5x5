def principal():
    matriz = [
        [2, 4, 6],
        [1, 3, 5],
        [7, 8, 9]
    ]

    print("--- IMPRESIÓN DE LA MATRIZ 3x3 ---")
    print()
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(f"{matriz[i][j]}\t", end="")
        print()

if __name__ == "__main__":
    principal()