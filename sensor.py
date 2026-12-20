import struct
from scapy.all import sniff, IP, UDP

sensores = {
    "172.24.120.157": "S01",
    "172.24.120.195": "S02",
    "172.24.120.226": "S03"
}

orientacoes = {}


def ler_rotacao(nome, dados):

    if len(dados) < 19:
        return

    if dados[1] != 1:
        return

    x, y, z, w = struct.unpack(">ffff", dados[2:18])

    orientacoes[nome] = [x, y, z, w]

    print(nome,
          round(x, 3),
          round(y, 3),
          round(z, 3),
          round(w, 3))


def receber(pacote):

    if IP not in pacote or UDP not in pacote:
        return

    ip = pacote[IP].src

    if ip not in sensores:
        return

    dados = bytes(pacote[UDP].payload)

    if len(dados) < 12:
        return

    tipo = int.from_bytes(dados[:4], "big")

    if tipo == 17:
        ler_rotacao(sensores[ip], dados[12:])

    elif tipo == 100:

        posicao = 12

        while posicao + 2 <= len(dados):

            tamanho = int.from_bytes(
                dados[posicao:posicao+2], "big"
            )

            posicao += 2

            if tamanho == 0:
                continue

            if posicao + tamanho > len(dados):
                break

            mensagem = dados[posicao:posicao+tamanho]

            if tamanho >= 4:

                tipo_interno = int.from_bytes(
                    mensagem[:4], "big"
                )

                if tipo_interno == 17:
                    ler_rotacao(sensores[ip], mensagem[4:])

            posicao += tamanho


if __name__ == "__main__":

    print("Recebendo orientações dos sensores...")

    sniff(
        filter="udp dst port 6969",
        prn=receber,
        store=False
    )