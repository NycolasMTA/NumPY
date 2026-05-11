import numpy as np

drone_a = np.random.uniform(0, 10, 3)

drone_b = np.random.uniform(0, 10, 3)

print(f"Coordenadas do Drone A: {drone_a}")
print(f"Coordenadas do Drone B: {drone_b}")

distancia = np.linalg.norm(drone_b - drone_a)

print(f"Distância entre os drones: {distancia:.2f} metros")

if distancia < 2.5:
    print("ALERTA DE COLISÃO")
else:
    print("Distância segura")