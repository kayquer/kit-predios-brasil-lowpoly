"""Posto de saúde de bairro: térreo branco com barrado e faixa verdes, telhado de telha de barro, marquise de concreto
na entrada, rampa com corrimão, painel de cobogó no lado, caixa d'água metálica sobre torre e ambulância
estacionada (sem cruz nem texto)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['verde_saude'] = '#2e9e6a'


def ambulancia(x, y, z):
    """Furgão branco de frente para -Y, faixa laranja e giroflex vermelho."""
    L.caixa((0.15, 0.2, 0.14), (x, y + 0.04, z + 0.025), 'branco', chanfro=0.008)      # baú
    L.caixa((0.15, 0.08, 0.09), (x, y - 0.1, z + 0.025), 'branco', chanfro=0.008)      # cabine
    L.caixa((0.13, 0.006, 0.05), (x, y - 0.143, z + 0.065), 'vidro_escuro')            # para-brisa
    L.caixa((0.154, 0.284, 0.02), (x, y + 0.0, z + 0.07), 'laranja')                   # faixa
    L.caixa((0.08, 0.03, 0.02), (x, y - 0.04, z + 0.165), 'vermelho')                  # giroflex
    for dy in (-0.09, 0.09):
        for s in (-1, 1):
            L.cilindro(0.028, 0.025, (x + s * 0.065, y + dy, z + 0.028), 'escuro', lados=8, rot=(0, 90 * s, 0))


def construir():
    z0 = 0.015
    L.caixa((1.28, 1.08, z0), (0, 0, 0), 'piso')
    L.caixa((0.42, 0.36, 0.006), (-0.42, -0.34, z0), 'grama')
    z1 = z0 + 0.04
    bx, by, bw, bd, bh = -0.1, 0.17, 1.0, 0.46, 0.3
    yf, xd = by - bd / 2, bx + bw / 2
    L.caixa((bw + 0.04, bd + 0.04, z1 - z0), (bx, by, z0), 'concreto')               # embasamento
    L.caixa((bw, bd, bh), (bx, by, z1), 'parede', chanfro=0.008)
    L.caixa((bw + 0.012, bd + 0.012, 0.06), (bx, by, z1), 'verde_saude')               # barrado
    L.caixa((bw + 0.012, bd + 0.012, 0.03), (bx, by, z1 + bh - 0.05), 'verde_saude')   # faixa
    L.telhado(bw, bd, 0.14, (bx, by, z1 + bh), 'terracota', beiral=0.04)
    # Janelas: frente (esquerda da entrada) e lado direito
    L.janelas('frente', yf, z1 + 0.16, bx - bw / 2 + 0.04, bx + 0.12, 3, 0.12, 0.09, 'vidro', moldura='concreto')
    L.janelas('direita', xd, z1 + 0.16, by + 0.02, by + 0.2, 1, 0.1, 0.09, 'vidro', moldura='concreto')
    # Painel de cobogó na lateral direita (fundo escuro com grade de concreto)
    cy0, cy1, cz0, cz1 = by - 0.2, by - 0.03, z1 + 0.07, z1 + 0.24
    L.caixa((0.012, cy1 - cy0 - 0.004, cz1 - cz0 - 0.004), (xd + 0.006, (cy0 + cy1) / 2, cz0 + 0.002), 'concreto_escuro')
    for i in range(5):
        y = cy0 + (cy1 - cy0) * i / 4
        L.caixa((0.018, 0.012, cz1 - cz0), (xd + 0.009, y, cz0), 'parede')
    for i in range(4):
        z = cz0 + (cz1 - cz0 - 0.012) * i / 3
        L.caixa((0.018, cy1 - cy0, 0.012), (xd + 0.009, (cy0 + cy1) / 2, z), 'parede')

    # Entrada: varanda, porta de vidro, marquise sobre dois pilares e rampa com corrimão
    ex = 0.24
    L.caixa((0.34, 0.2, z1 - z0), (ex, yf - 0.1, z0), 'concreto')
    L.placa(0.16, 0.2, (ex, yf, z1 + 0.1), 'vidro_escuro', 'frente')
    L.caixa((0.4, 0.26, 0.025), (ex, yf - 0.12, z1 + 0.23), 'parede')
    L.caixa((0.404, 0.264, 0.012), (ex, yf - 0.12, z1 + 0.255), 'verde_saude')
    for x in (ex - 0.17, ex + 0.17):
        L.cilindro(0.016, 0.23, (x, yf - 0.22, z1), 'parede', lados=6)
    rx0, rx1, ry = -0.38, ex - 0.17, yf - 0.06
    L.prisma([(rx0, 0), (rx1, 0), (rx1, z1 - z0)], 0.09, (0, ry, z0), 'concreto', eixo='Y')
    for yy in (ry - 0.045, ry + 0.045):
        L.cano((rx0, yy, z0 + 0.07), (rx1, yy, z1 + 0.07), 0.006, 'metal_escuro', lados=4)
        for x in (rx0 + 0.01, (rx0 + rx1) / 2, rx1 - 0.01):
            t = (x - rx0) / (rx1 - rx0)
            L.caixa((0.008, 0.008, 0.07), (x, yy, z0 + (z1 - z0) * t), 'metal_escuro')

    # Caixa d'água metálica sobre torre, nos fundos à esquerda
    tx, ty, th = -0.5, 0.45, 0.42
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.caixa((0.016, 0.016, th), (tx + sx * 0.045, ty + sy * 0.045, z0), 'metal_escuro')
    L.caixa((0.11, 0.11, 0.012), (tx, ty, z0 + th - 0.012), 'metal_escuro')
    L.cilindro(0.07, 0.12, (tx, ty, z0 + th), 'metal', lados=10)
    L.cilindro(0.074, 0.035, (tx, ty, z0 + th + 0.12), 'metal', lados=10, r_topo=0.01)
    L.caixa((0.075, 0.075, 0.006), (tx, ty, z0 + 0.2), 'metal_escuro')

    # Estacionamento com ambulância e árvore no jardim
    for x in (0.35, 0.53):
        L.caixa((0.012, 0.3, 0.003), (x, -0.36, z0), 'branco')
    ambulancia(0.44, -0.36, z0)
    L.arvore((-0.42, -0.36, z0), 0.42, 'verde')
    L.arbusto((-0.25, -0.4, z0), 0.05, 'verde_escuro')


L.principal(__file__, construir)
