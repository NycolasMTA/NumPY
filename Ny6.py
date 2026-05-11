import numpy as np

imagem = np.random.randint(0, 256, size=(8, 8))

print("Imagem capturada (8x8)")
print(imagem)
print()

regiao_central = imagem[2:6, 2:6]

print("Região de interesse (centro 4x4)")
print(regiao_central)
print()

media = np.mean(regiao_central)

print(f"Média de intensidade da região central: {media:.2f}")

if media > 120:
    print("Engrenagem centralizada e detectada")
else:
    print("Área vazia ou peça desalinhada")