import csv
import time
from pathlib import Path

from scapy.all import AsyncSniffer
from sensor import receber, orientacoes

pasta = Path(__file__).resolve().parent / "data"
pasta.mkdir(exist_ok=True)

caminho = pasta / "captura.csv"

captura = AsyncSniffer(
    filter="udp dst port 6969",
    prn=receber,
    store=False
)

captura.start()

inicio = time.monotonic()

try:

    with open(caminho, "w", newline="") as arquivo:

        escritor = csv.writer(arquivo)

        escritor.writerow([
            "tempo", "sensor", "x", "y", "z", "w"
        ])

        arquivo.flush()

        print("Arquivo criado:", caminho)
        print("Gravando automaticamente...")
        print("Pressione Ctrl+C para finalizar")

        while True:

            tempo = time.monotonic() - inicio

            for nome, quat in orientacoes.copy().items():

                escritor.writerow([
                    round(tempo, 4),
                    nome,
                    *quat
                ])

            arquivo.flush()

            time.sleep(0.05)

except KeyboardInterrupt:

    print("\nGravacao finalizada")
    print("Arquivo salvo em:", caminho)

finally:

    if captura.running:
        captura.stop()