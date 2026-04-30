import numpy as np

Temperatura = np.random.randint(20, 81, 30)
limite = Temperatura[Temperatura >75]
print(f"A temperatura máxima foi de: {Temperatura.max()} A temperatura mínima foi de: {Temperatura.min()} A temperatura média foi de: {Temperatura.mean():.2f}")
print(f"A temperatura ultrapassou o limite {len(limite)} vezes")