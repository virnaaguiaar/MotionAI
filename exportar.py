import pandas as pd
import numpy as np
from pathlib import Path

pasta = Path(__file__).resolve().parent / "data"

dados = pd.read_csv(pasta / "captura.csv")

sensores = {
    "S01": "pelvis_imu",
    "S02": "femur_r_imu",
    "S03": "tibia_r_imu"
}

dados = dados[dados["sensor"].isin(sensores)]

tabela = dados.pivot_table(
    index="tempo",
    columns="sensor",
    values=["w", "x", "y", "z"],
    aggfunc="last"
).sort_index()

colunas = [
    (eixo, sensor)
    for sensor in sensores
    for eixo in ["w", "x", "y", "z"]
]

tabela = tabela.reindex(columns=colunas)
tabela = tabela.dropna()

if tabela.empty:
    raise ValueError(
        "Nao existem registros completos dos tres sensores"
    )

for sensor in sensores:

    col = [(eixo, sensor) for eixo in ["w", "x", "y", "z"]]

    quat = tabela[col].to_numpy()

    norma = np.linalg.norm(quat, axis=1)

    if np.any(~np.isfinite(norma)) or np.any(norma < 0.000001):
        raise ValueError("Quaternion invalido em " + sensor)

    tabela[col] = quat / norma[:, None]

tabela.index = tabela.index - tabela.index[0]


def salvar_sto(nome, registros):

    caminho = pasta / nome

    with open(caminho, "w") as arquivo:

        arquivo.write("DataRate=20\n")
        arquivo.write("DataType=Quaternion\n")
        arquivo.write("version=3\n")
        arquivo.write("OpenSimVersion=4.0\n")
        arquivo.write("endheader\n")

        arquivo.write(
            "time\t" + "\t".join(sensores.values()) + "\n"
        )

        for tempo, linha in registros.iterrows():

            valores = [f"{tempo:.6f}"]

            for sensor in sensores:

                quat = [
                    linha[(eixo, sensor)]
                    for eixo in ["w", "x", "y", "z"]
                ]

                texto = ",".join(
                    f"{valor:.8f}" for valor in quat
                )

                valores.append(texto)

            arquivo.write("\t".join(valores) + "\n")

    print("Arquivo criado:", caminho)


salvar_sto("placement.sto", tabela.iloc[:1])

salvar_sto("movement.sto", tabela)

print("Registros completos:", len(tabela))
print("Duracao:", round(tabela.index[-1], 2), "segundos")