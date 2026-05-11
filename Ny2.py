import numpy as np

matriz = np.random.randint(-10, 10, size = (3, 3))
print(f"A matriz :\n {matriz}")
print(f"A soma da diagonal principal é de: {matriz.diagonal().sum()} ")
print(f"A soma da diagonal segundaria é de: {np.fliplr(matriz).diagonal().sum()}")