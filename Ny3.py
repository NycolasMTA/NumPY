import numpy as np

Prevencao = np.random.randint(1, 101, size=10)

PrevencaoMin = Prevencao.min()
PrevencaoMax = Prevencao.max()

PrevencaoResultado = (Prevencao - PrevencaoMin) / (PrevencaoMax - PrevencaoMin)

print(f"Dados originais (RPM, vibração, etc):\n{Prevencao}\n")
print(f"Dados normalizados (0 a 1):\n{PrevencaoResultado}")