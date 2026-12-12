"""Palafita de beira de rio da Amazônia: casa de tábuas pintadas de turquesa com janelas amarelas sobre esteios de
madeira, assoalho com varanda, guarda-corpo e rede, telhado de duas águas de telha metálica vermelha, caixa d'água azul,
passarela de tábuas até a margem e uma canoa na água."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['turquesa_tabua'] = '#3fb3b0'
L.PALETA['rio'] = '#5a9fb0'


def canoa(x, y, z, comp=0.36):
    """Canoa de madeira ao longo de X, com proa e popa em ponta."""
    perfil = [(-comp / 2, 0.035), (-comp / 2 + 0.06, 0.0), (comp / 2 - 0.06, 0.0), (comp / 2, 0.035)]
    L.prisma(perfil, 0.08, (x, y, z), 'madeira', eixo='Y')
    L.caixa((comp - 0.12, 0.05, 0.008), (x, y, z + 0.03), 'madeira_escura')
    L.caixa((0.014, 0.074, 0.01), (x + 0.04, y, z + 0.032), 'madeira_clara')    # banco


def construir():
    z0 = 0.012
    L.caixa((1.18, 1.08, z0), (0, 0, 0), 'rio')                               # água do rio
    L.caixa((1.18, 0.24, 0.03), (0, 0.42, 0), 'terra')                         # margem nos fundos
    zd = z0 + 0.24                                                             # assoalho
    dx, dy, dw, dd = -0.05, -0.02, 0.78, 0.62
    for x in (dx - dw / 2 + 0.04, dx, dx + dw / 2 - 0.04):                     # esteios
        for y in (dy - dd / 2 + 0.04, dy, dy + dd / 2 - 0.04):
            L.caixa((0.035, 0.035, zd - 0.0), (x, y, 0.0), 'madeira_escura')
    L.caixa((dw, dd, 0.025), (dx, dy, zd), 'madeira')
    zf = zd + 0.025
    # Casa de tábuas
    hx, hy, hw, hd, hh = dx, dy + 0.1, 0.6, 0.4, 0.29
    yf, xd = hy - hd / 2, hx + hw / 2
    L.caixa((hw, hd, hh), (hx, hy, zf), 'turquesa_tabua', chanfro=0.005)
    for k in range(4):                                                         # frestas das tábuas
        L.caixa((hw + 0.006, hd + 0.006, 0.005), (hx, hy, zf + 0.05 + k * 0.055), 'verde_escuro')
    L.telhado(hw, hd, 0.14, (hx, hy, zf + hh), 'telhado_vermelho', beiral=0.05)
    L.placa(0.1, 0.19, (hx - 0.08, yf, zf + 0.095), 'amarelo', 'frente', espessura=0.012)          # porta
    for x in (hx - 0.22, hx + 0.12):
        L.placa(0.12, 0.09, (x, yf, zf + 0.17), 'amarelo', 'frente', espessura=0.012)
        L.placa(0.09, 0.07, (x, yf - 0.012, zf + 0.17), 'vidro_escuro', 'frente', espessura=0.004)
    L.placa(0.12, 0.09, (xd, hy + 0.05, zf + 0.17), 'amarelo', 'direita', espessura=0.012)
    L.placa(0.09, 0.07, (xd + 0.012, hy + 0.05, zf + 0.17), 'vidro_escuro', 'direita', espessura=0.004)
    # Varanda da frente: guarda-corpo e rede
    vy = dy - dd / 2 + 0.012
    for x in (dx - dw / 2 + 0.012, dx + 0.1, dx + dw / 2 - 0.012):
        L.caixa((0.018, 0.018, 0.2), (x, vy, zf), 'madeira_escura')
    for x0, x1 in ((dx - dw / 2, dx - 0.02),):
        L.caixa((x1 - x0, 0.014, 0.014), ((x0 + x1) / 2, vy, zf + 0.12), 'madeira_clara')
    L.caixa((0.014, dd - 0.03, 0.014), (dx + dw / 2 - 0.012, dy, zf + 0.12), 'madeira_clara')
    L.caixa((0.018, 0.018, 0.2), (dx + dw / 2 - 0.012, yf - 0.0, zf), 'madeira_escura')
    L.caixa((0.18, 0.05, 0.012), (dx + 0.21, vy + 0.07, zf + 0.09), 'toldo_vermelho', rot=(0, 8, 0))  # rede
    L.cano((dx + 0.11, vy + 0.07, zf + 0.15), (dx + 0.12, vy + 0.07, zf + 0.1), 0.004, 'madeira_clara', lados=3)
    L.cano((dx + 0.31, vy + 0.07, zf + 0.15), (dx + 0.3, vy + 0.07, zf + 0.085), 0.004, 'madeira_clara', lados=3)
    # Caixa d'água azul no canto do assoalho
    L.cilindro(0.05, 0.08, (dx + dw / 2 - 0.07, dy + dd / 2 - 0.07, zf), 'fibra_azul', lados=8, r_topo=0.056)
    # Passarela de tábuas até a margem, sobre estacas
    px = dx + dw / 2 + 0.07
    L.caixa((0.14, 0.4, 0.02), (px, dy + 0.12, zd), 'madeira_clara')
    for y in (dy - 0.06, dy + 0.12, dy + 0.3):
        for s in (-1, 1):
            L.caixa((0.02, 0.02, zd), (px + s * 0.055, y, 0.0), 'madeira_escura')
    ya = dy + 0.32                                                             # rampa de tábua até a margem
    L.prisma([(ya, zd), (ya, zd + 0.02), (0.5, 0.05), (0.5, 0.03)], 0.14, (px, 0, 0), 'madeira_clara', eixo='X')
    # Canoa na água
    canoa(-0.3, -0.45, z0)


L.principal(__file__, construir)
