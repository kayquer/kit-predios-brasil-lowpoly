"""Casa de taipa (pau a pique) da roça: paredes de barro com um resto de caiação branca e barrado azul, um pedaço do
trançado de varas aparecendo, telhado de telha colonial com beiral largo, janelas e porta de tábua, chaminé do
fogão a lenha, monte de lenha, cerca de varas, pé de mamão e pilão no terreiro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['barro'] = '#b98a5e'
L.PALETA['barro_escuro'] = '#8f6440'
L.PALETA['cal'] = '#eee6d6'
L.PALETA['azul_anil'] = '#3c67b0'


def mamoeiro(x, y, z, h=0.42):
    """Pé de mamão: tronco fino, copa de folhas em guarda-chuva e mamões pendurados."""
    L.cilindro(0.018, h, (x, y, z), 'concreto_escuro', lados=5, r_topo=0.012)
    L.esfera(0.11, (x, y, z + h + 0.01), 'verde', escala=(1, 1, 0.3))
    L.esfera(0.05, (x, y, z + h + 0.03), 'verde_escuro', escala=(1, 1, 0.8))
    for (dx, dy) in ((0.022, -0.012), (-0.018, -0.016), (0.0, 0.022)):
        L.caixa((0.022, 0.022, 0.04), (x + dx, y + dy, z + h - 0.07), 'laranja')


def construir():
    z0 = 0.012
    L.caixa((1.18, 0.93, z0), (0, 0, 0), 'terra')
    bx, by, bw, bd, bh = -0.08, 0.12, 0.7, 0.42, 0.3
    yf, xd = by - bd / 2, bx + bw / 2
    L.caixa((bw + 0.02, bd + 0.02, 0.02), (bx, by, z0), 'barro_escuro')                 # baldrame de pedra
    L.caixa((bw, bd, bh), (bx, by, z0), 'barro', chanfro=0.008)
    # Caiação gasta só em volta da janela da direita, com barrado azul de anil
    L.caixa((0.22, 0.008, bh - 0.1), (bx + 0.25, yf - 0.004, z0 + 0.06), 'cal')
    L.caixa((0.226, 0.01, 0.05), (bx + 0.25, yf - 0.005, z0 + 0.02), 'azul_anil')
    # Pedaço do reboco caído mostrando o trançado de varas
    rx, rz = bx - 0.29, z0 + 0.12
    L.caixa((0.1, 0.01, 0.12), (rx, yf - 0.005, rz), 'barro_escuro')
    for k in range(3):
        L.caixa((0.008, 0.012, 0.116), (rx - 0.035 + k * 0.035, yf - 0.006, rz + 0.002), 'madeira')
    for k in range(3):
        L.caixa((0.094, 0.018, 0.008), (rx, yf - 0.009, rz + 0.025 + k * 0.035), 'madeira_clara')
    # Telhado de telha colonial com beiral largo e cumeeira
    L.telhado(bw, bd, 0.2, (bx, by, z0 + bh), 'terracota', beiral=0.1)
    L.caixa((bw + 0.19, 0.03, 0.02), (bx, by, z0 + bh + 0.19), 'terracota_escura')
    # Porta e janelas de tábua
    L.placa(0.1, 0.22, (bx + 0.08 + 0.0, yf, z0 + 0.11 + 0.0), 'madeira_escura', 'frente', espessura=0.012)
    L.placa(0.12, 0.016, (bx + 0.08, yf, z0 + 0.228), 'madeira', 'frente', espessura=0.02)
    for x in (bx - 0.15, bx + 0.25):
        L.placa(0.11, 0.1, (x, yf, z0 + 0.18), 'madeira', 'frente', espessura=0.014)
        L.placa(0.006, 0.1, (x, yf - 0.014, z0 + 0.18), 'madeira_escura', 'frente', espessura=0.004)
    L.placa(0.1, 0.1, (xd, by + 0.05, z0 + 0.18), 'madeira', 'direita', espessura=0.016)
    # Chaminé do fogão a lenha encostada no lado direito, atravessando o beiral
    cx, cy = xd + 0.056, by + 0.1
    L.caixa((0.1, 0.12, 0.42), (cx, cy, z0), 'barro', chanfro=0.006)
    L.caixa((0.11, 0.13, 0.025), (cx, cy, z0 + 0.42), 'barro_escuro')
    L.caixa((0.06, 0.07, 0.03), (cx, cy, z0 + 0.445), 'escuro')
    # Monte de lenha
    for k in range(3):
        L.cilindro(0.016, 0.16, (xd + 0.07 + k * 0.035, by - 0.1, z0 + 0.016), 'madeira', lados=5, rot=(90, 0, 0))
    L.cilindro(0.016, 0.16, (xd + 0.087, by - 0.1, z0 + 0.044), 'madeira_escura', lados=5, rot=(90, 0, 0))
    L.cilindro(0.016, 0.16, (xd + 0.122, by - 0.1, z0 + 0.044), 'madeira', lados=5, rot=(90, 0, 0))

    # Cerca de varas na frente e nos lados do terreiro
    fy = -0.44
    for x in (-0.56, -0.3, -0.04, 0.22, 0.48):
        if abs(x - (-0.04)) < 0.01:
            continue                                                                    # vão da porteira
        L.caixa((0.022, 0.022, 0.17), (x, fy, z0), 'madeira_escura')
    for zz in (0.07, 0.13):
        L.caixa((0.27, 0.012, 0.012), (-0.43, fy, z0 + zz), 'madeira')
        L.caixa((0.27, 0.012, 0.012), (0.35, fy, z0 + zz), 'madeira')
        for x in (-0.56, 0.56):
            L.caixa((0.012, 0.34, 0.012), (x, fy + 0.17, z0 + zz), 'madeira')
    for x in (-0.56, 0.56):
        L.caixa((0.022, 0.022, 0.17), (x, fy + 0.34, z0), 'madeira_escura')
    # Mamoeiro e pilão no terreiro
    mamoeiro(-0.44, -0.28, z0)
    L.cilindro(0.03, 0.08, (0.4, -0.25, z0), 'madeira', lados=6, r_topo=0.024)          # pilão
    L.cano((0.4, -0.25, z0 + 0.07), (0.43, -0.25, z0 + 0.2), 0.008, 'madeira_clara', lados=4)


L.principal(__file__, construir)
