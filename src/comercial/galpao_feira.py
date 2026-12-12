"""Feira coberta de bairro: cobertura metálica verde em arco sobre pilares, sem paredes, e por baixo duas filas de
bancas com lonas coloridas, frutas e verduras nas bancadas e caixotes de madeira empilhados."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def arco_y(y0, y1, comp, zb, flecha, esp, cor, n=8):
    """Cobertura em arco vencendo Y de y0 a y1, estendida ao longo de X."""
    cy, a = (y0 + y1) / 2, (y1 - y0) / 2
    fora = [(cy - a * math.cos(math.pi * i / n), zb + flecha * math.sin(math.pi * i / n)) for i in range(n + 1)]
    dentro = [(cy - (a - esp) * math.cos(math.pi * i / n), zb - esp + flecha * math.sin(math.pi * i / n))
              for i in range(n, -1, -1)]
    return L.prisma(fora + dentro, comp, (0, 0, 0), cor, eixo='X')


def banca(x, y, z, lona, frutas, virada):
    """Banca de feira: bancada de madeira, lona de duas águas sobre quatro varetas e produtos por cima."""
    w, d = 0.28, 0.15
    L.caixa((w, d, 0.1), (x, y, z), 'madeira')
    L.caixa((w + 0.01, d + 0.01, 0.012), (x, y, z + 0.1), 'madeira_escura')
    for k, cor in enumerate(frutas):
        L.caixa((0.075, 0.1, 0.025), (x - 0.09 + k * 0.09, y, z + 0.112), cor)
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.cano((x + sx * (w / 2 - 0.005), y + sy * (d / 2 - 0.005), z), (x + sx * (w / 2 - 0.005),
                   y + sy * (d / 2 - 0.005), z + 0.27), 0.004, 'metal', lados=3)
    L.telhado(w + 0.02, d + 0.04, 0.05, (x, y, z + 0.27), lona, beiral=0.0)
    L.caixa((0.08, 0.06, 0.05), (x + 0.08, y + virada * 0.12, z), 'madeira_clara')     # caixotes no chão
    L.caixa((0.07, 0.05, 0.012), (x + 0.08, y + virada * 0.12, z + 0.05), frutas[0])


def construir():
    z0 = 0.012
    L.caixa((1.58, 0.98, z0), (0, 0, 0), 'concreto')
    # Pilares, vigas e cobertura em arco
    y0, y1, zb = -0.42, 0.42, z0 + 0.42
    for x in (-0.72, -0.43, -0.14, 0.14, 0.43, 0.72):
        for y in (y0 + 0.02, y1 - 0.02):
            L.caixa((0.035, 0.035, zb - z0), (x, y, z0), 'metal_escuro')
    for y in (y0 + 0.02, y1 - 0.02):
        L.caixa((1.5, 0.04, 0.035), (0, y, zb - 0.035), 'metal_escuro')
    arco_y(y0 - 0.03, y1 + 0.03, 1.56, zb, 0.2, 0.018, 'telhado_verde')
    for x in (-0.43, 0.0, 0.43):                                                       # tirantes
        L.caixa((0.012, y1 - y0, 0.012), (x, 0, zb - 0.03), 'metal_escuro')

    # Duas filas de bancas
    lonas = ('toldo_vermelho', 'toldo_amarelo', 'azul_pastel', 'laranja')
    produtos = (('laranja', 'verde', 'vermelho'), ('amarelo', 'banana', 'flor_rosa'),
                ('verde_escuro', 'vermelho', 'terra'), ('banana', 'laranja', 'roxo'))
    for i, x in enumerate((-0.54, -0.18, 0.18, 0.54)):
        banca(x, -0.17, z0, lonas[i], produtos[i], -1)
        banca(x, 0.19, z0, lonas[(i + 2) % 4], produtos[(i + 1) % 4], 1)
    # Carrinho de mão e pilha de caixotes na frente
    for k in range(3):
        L.caixa((0.08, 0.06, 0.05), (-0.72 + 0.0, -0.38, z0 + k * 0.05), 'madeira_clara')
    L.caixa((0.08, 0.06, 0.05), (-0.63, -0.38, z0), 'madeira_clara')


L.principal(__file__, construir)
