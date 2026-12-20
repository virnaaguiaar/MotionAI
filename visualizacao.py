import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.spatial.transform import Rotation
from scapy.all import AsyncSniffer

from sensor import receber, orientacoes


captura = AsyncSniffer(
    filter="udp dst port 6969",
    prn=receber,
    store=False
)

captura.start()

fig = plt.figure(figsize=(12, 5))

graficos = []

for i in range(3):

    ax = fig.add_subplot(1, 3, i+1, projection="3d")
    graficos.append(ax)


nomes = ["S01", "S02", "S03"]

cores = ["red", "green", "blue"]


def atualizar(frame):

    for ax, nome in zip(graficos, nomes):

        ax.clear()

        ax.set_xlim(-1, 1)
        ax.set_ylim(-1, 1)
        ax.set_zlim(-1, 1)

        ax.set_box_aspect([1, 1, 1])

        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")

        if nome not in orientacoes:
            ax.set_title(nome + " - aguardando")
            continue

        ax.set_title(nome)

        quat = orientacoes[nome]

        if sum(q*q for q in quat) < 0.000001:
            continue

        rotacao = Rotation.from_quat(quat)

        eixos = rotacao.apply([
            [1, 0, 0],
            [0, 1, 0],
            [0, 0, 1]
        ])

        for eixo, cor in zip(eixos, cores):

            ax.quiver(
                0, 0, 0,
                eixo[0], eixo[1], eixo[2],
                color=cor
            )


animacao = FuncAnimation(
    fig,
    atualizar,
    interval=100,
    cache_frame_data=False
)

plt.tight_layout()

try:
    plt.show()
finally:
    captura.stop()