import numpy as np

matriz = np.random.randint(-10, 10, size = (3, 3))
print(f"A soma da diagonal principal é: {matriz.diagonal().sum()}")
print(f"A soma da diagonal segundaria é: {np.fliplr(matriz).diagonal().sum()}")
print("A matriz antes da transformação\n", matriz, "\n")

matriz[matriz < 0] = 0
print("A matriz depois da transformação\n",matriz)
