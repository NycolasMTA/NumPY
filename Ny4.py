import numpy as np

Maquinas = np.random.randint(50, 201, size = (4, 3)) 
print(f"Total produzido por cada máquina: {Maquinas.sum(axis = 1)}")
print(f"Total produzido por cada turno: {Maquinas.sum(axis = 0)}")
print(f"A maquina com maior produção total foi o: {np.argmax(Maquinas.sum(axis=1))}")