import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from scapy.all import AsyncSniffer

from sensor import receber, orientacoes
from calibracao import calibrar, corrigir, referencias
from movimento import criar_segmento, calcular_angulo


captura = AsyncSniffer(
    filter="udp dst port 6969",
    prn=receber,
    store=False
)

captura.start()

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection="3d")

nomes = ["S01", "S02", "S03"]

femur = 0.42
tibia = 0.43


def tecla(evento):

    if evento.key == "c":

        if all(nome in orientacoes for nome in nomes):
            calibrar(orientacoes)

        else:
            print("Sensores ainda nao conectados")


def atualizar(frame):

    ax.clear()

    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(-1, 1)

    ax.set_box_aspect([1, 1, 1])

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    if not all(nome in orientacoes for nome in nomes):

        ax.set_title("Aguardando sensores")
        return

    if not all(nome in referencias for nome in nomes):

        ax.set_title("Pressione C para calibrar")
        return

    r1 = corrigir("S01", orientacoes["S01"])
    r2 = corrigir("S02", orientacoes["S02"])
    r3 = corrigir("S03", orientacoes["S03"])

    pelve = np.array([0, 0, 0])

    joelho = criar_segmento(pelve, r2, femur)

    tornozelo = criar_segmento(joelho, r3, tibia)

    superior = pelve + r1.apply([0, 0, 0.45])

    pontos = np.array([
        superior,
        pelve,
        joelho,
        tornozelo
    ])

    ax.plot(
        pontos[:, 0],
        pontos[:, 1],
        pontos[:, 2],
        color="blue",
        linewidth=5,
        marker="o"
    )

    ax.scatter(*pelve, color="red", s=100)

    ax.scatter(
        *((pelve + joelho) / 2),
        color="red",
        s=100
    )

    ax.scatter(
        *((joelho + tornozelo) / 2),
        color="red",
        s=100
    )

    angulo_joelho = calcular_angulo(
        joelho - pelve,
        tornozelo - joelho
    )

    angulo_quadril = calcular_angulo(
        r1.apply([0, 0, -1]),
        joelho - pelve
    )

    ax.set_title(
        f"Quadril: {angulo_quadril:.1f}° | "
        f"Joelho: {angulo_joelho:.1f}°"
    )


fig.canvas.mpl_connect("key_press_event", tecla)

animacao = FuncAnimation(
    fig,
    atualizar,
    interval=100,
    cache_frame_data=False
)

try:
    plt.show()

finally:

    if captura.running:
        captura.stop()