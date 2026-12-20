import numpy as np
from scipy.spatial.transform import Rotation


def rotacao_relativa(quat1, quat2):

    r1 = Rotation.from_quat(quat1)
    r2 = Rotation.from_quat(quat2)

    return r1.inv() * r2


def calcular_angulo(v1, v2):

    produto = np.dot(v1, v2)

    norma = np.linalg.norm(v1) * np.linalg.norm(v2)

    if norma == 0:
        return 0

    valor = np.clip(produto / norma, -1, 1)

    return np.degrees(np.arccos(valor))


def criar_segmento(origem, rotacao, tamanho):

    vetor = [0, 0, -tamanho]

    return origem + rotacao.apply(vetor)