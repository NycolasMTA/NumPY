import numpy as np 

temperatura = np.random.randint(20, 81, size = 30)
limite = np.sum(temperatura > 75)
print(f"A temperatura máxima é de: {temperatura.max()} A temperatura mínima é de: {temperatura.min()} A temperatura média é de: {temperatura.mean():.2f}")
print(f"Ele ultrapassou o limite de segurança {limite} vezes")