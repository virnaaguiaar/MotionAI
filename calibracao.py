from scipy.spatial.transform import Rotation

referencias = {}


def calibrar(orientacoes):

    for nome, quat in orientacoes.items():
        referencias[nome] = Rotation.from_quat(quat)

    print("Sensores calibrados")


def corrigir(nome, quat):

    atual = Rotation.from_quat(quat)

    if nome in referencias:
        return atual * referencias[nome].inv()

    return atual