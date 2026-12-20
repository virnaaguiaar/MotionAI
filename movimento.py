from scipy.spatial.transform import Rotation

quat = [0, 0, 0.7071, 0.7071]

rotacao = Rotation.from_quat(quat)

angulos = rotacao.as_euler("xyz", degrees=True)

print("Rotação X:", angulos[0])
print("Rotação Y:", angulos[1])
print("Rotação Z:", angulos[2])