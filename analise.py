import pandas as pd
import matplotlib.pyplot as plt

dados = pd.read_csv("data/captura.csv")

sensores = dados["sensor"].unique()

for sensor in sensores:

    dados_sensor = dados[dados["sensor"] == sensor]

    plt.figure(figsize=(10, 5))

    for eixo in ["x", "y", "z", "w"]:

        plt.plot(
            dados_sensor["tempo"],
            dados_sensor[eixo],
            label=eixo
        )

    plt.title("Orientacao - " + sensor)
    plt.xlabel("Tempo (s)")
    plt.ylabel("Quaternion")
    plt.legend()
    plt.grid()

plt.show()