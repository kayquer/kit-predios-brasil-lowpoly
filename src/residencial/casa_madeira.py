"""Casa de madeira do Sul, de tábua e mata-junta pintada de verde, sobre porão alto de pedra: telhado íngreme com
empena para a frente e lambrequim branco recortado, janelas com venezianas vermelhas, varanda lateral com guarda-corpo
e escada de madeira, chaminé de tijolo e uma araucária no quintal."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['tabua_verde'] = '#79a86e'
L.PALETA['mata_junta'] = '#567f4e'


def lambrequim(x0, z0, x1, z1, y, esp, cor, dentes=7, fundo=0.028):
    """Faixa recortada em dentes ao longo de uma linha inclinada no plano XZ (beira da empena)."""
    pts_topo = [(x0, z0), (x1, z1)]
    baixo = []
    for i in range(dentes, -1, -1):
        t = i / dentes
        x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t
        baixo.append((x, z - fundo))
        if i > 0:
            tm = (i - 0.5) / dentes
            baixo.append((x0 + (x1 - x0) * tm, z0 + (z1 - z0) * tm - fundo * 0.35))
    return L.prisma(pts_topo + baixo, esp, (0, y, 0), cor, eixo='Y')


def araucaria(x, y, z, h=0.92):
    L.cilindro(0.025, h, (x, y, z), 'madeira_escura', lados=5, r_topo=0.012)
    for (zz, r, rt) in ((h * 0.7, 0.07, 0.13), (h * 0.82, 0.1, 0.18), (h * 0.93, 0.1, 0.17)):   # copa em candelabro
        L.cilindro(r, 0.045, (x, y, z + zz), 'verde_escuro', lados=7, r_topo=rt)
    L.cilindro(0.17, 0.012, (x, y, z + h * 0.93 + 0.045), 'verde', lados=7, r_topo=0.12)


def construir():
    z0 = 0.012
    L.caixa((1.18, 0.98, z0), (0, 0, 0), 'grama')
    bx, by, bw, bd = -0.12, 0.08, 0.56, 0.58
    zp = z0 + 0.12                                                    # piso sobre o porão
    wh = 0.32
    yf, xd = by - bd / 2, bx + bw / 2
    L.caixa((bw + 0.03, bd + 0.03, zp - z0), (bx, by, z0), 'pedra', chanfro=0.006)  # porão de pedra
    L.placa(0.08, 0.06, (bx - 0.12, yf - 0.015, z0 + 0.06), 'escuro', 'frente', espessura=0.006)  # respiro
    L.caixa((bw, bd, wh), (bx, by, zp), 'tabua_verde', chanfro=0.006)
    # mata-juntas (frente e lado direito)
    for i in range(7):
        x = bx - bw / 2 + 0.05 + i * (bw - 0.1) / 6
        L.caixa((0.01, 0.006, wh - 0.01), (x, yf - 0.003, zp), 'mata_junta')
    for i in range(7):
        y = yf + 0.05 + i * (bd - 0.1) / 6
        L.caixa((0.006, 0.01, wh - 0.01), (xd + 0.003, y, zp), 'mata_junta')
    for (cx, cy, sx, sy) in ((bx, yf - 0.008, bw + 0.02, 0.012), (xd + 0.008, by, 0.012, bd + 0.02)):
        L.caixa((sx, sy, 0.025), (cx, cy, zp), 'parede')                 # rodapé
    # Telhado íngreme com a empena virada para a frente, empena de tábua e lambrequim
    zt, rh, be = zp + wh, 0.34, 0.05
    L.telhado(bw, bd, rh, (bx, by, zt), 'terracota', beiral=be, eixo='Y')
    L.prisma([(bx - bw / 2 - be, 0), (bx + bw / 2 + be, 0), (bx, rh)], 0.006, (0, yf - be - 0.003, zt),
             'tabua_verde', eixo='Y')                                      # empena de tábua
    ye = yf - be - 0.012
    zap = zt + rh
    lambrequim(bx - bw / 2 - be, zt, bx, zap, ye, 0.012, 'parede')
    lambrequim(bx, zap, bx + bw / 2 + be, zt, ye, 0.012, 'parede')
    L.placa(0.07, 0.09, (bx, yf - be - 0.006, zt + 0.11), 'vidro_escuro', 'frente', espessura=0.008)   # janelinha do sótão
    # Janelas com venezianas
    for x in (bx - 0.14, bx + 0.12):
        L.placa(0.1, 0.15, (x, yf, zp + 0.17), 'parede', 'frente', espessura=0.012)
        L.placa(0.08, 0.13, (x, yf - 0.012, zp + 0.17), 'vidro_escuro', 'frente', espessura=0.004)
        for s in (-1, 1):
            L.placa(0.045, 0.14, (x + s * 0.075, yf, zp + 0.17), 'telhado_vermelho', 'frente', espessura=0.01)
    L.placa(0.1, 0.15, (xd, by + 0.16, zp + 0.17), 'parede', 'direita', espessura=0.012)
    L.placa(0.08, 0.13, (xd + 0.012, by + 0.16, zp + 0.17), 'vidro_escuro', 'direita', espessura=0.004)
    # Varanda lateral (lado +X): assoalho, porta, pilares, guarda-corpo, telhado de meia-água e escada
    vx0, vx1, vy0, vy1 = xd, xd + 0.2, yf + 0.02, by + 0.06
    vcx, vcy = (vx0 + vx1) / 2, (vy0 + vy1) / 2
    L.caixa((vx1 - vx0, vy1 - vy0, zp - z0 - 0.015), (vcx, vcy, z0), 'pedra')
    L.caixa((vx1 - vx0 + 0.01, vy1 - vy0 + 0.01, 0.015), (vcx, vcy, zp - 0.015), 'madeira')
    L.placa(0.1, 0.2, (xd, vcy - 0.03, zp + 0.1), 'madeira_escura', 'direita', espessura=0.012)
    for (x, y) in ((vx1 - 0.015, vy0 + 0.015), (vx1 - 0.015, vy1 - 0.015)):
        L.caixa((0.02, 0.02, 0.24), (x, y, zp), 'parede')
    L.caixa((0.012, vy1 - vy0 - 0.09, 0.012), (vx1 - 0.015, vcy + 0.04, zp + 0.12), 'parede')  # corrimão
    for k in range(4):
        L.caixa((0.008, 0.008, 0.12), (vx1 - 0.015, vy0 + 0.13 + k * 0.05, zp), 'parede')
    L.prisma([(vx0, zp + 0.3), (vx1 + 0.04, zp + 0.23), (vx1 + 0.04, zp + 0.245), (vx0, zp + 0.315)],
             vy1 - vy0 + 0.06, (0, vcy, 0), 'terracota', eixo='Y')
    for k in range(4):                                                     # escada de madeira
        L.caixa((0.1, 0.045, (zp - z0) * (k + 1) / 4), (vcx + 0.03, vy0 - 0.135 + k * 0.03, z0), 'madeira')
    # Chaminé de tijolo nos fundos
    L.caixa((0.08, 0.08, 0.52), (bx - 0.14, by + 0.2, zp + 0.1), 'tijolo')
    L.caixa((0.09, 0.09, 0.02), (bx - 0.14, by + 0.2, zp + 0.62), 'concreto_escuro')
    # Araucária e canteiro
    araucaria(-0.39, -0.3, z0)
    L.arbusto((0.05, -0.32, z0), 0.05, 'flor_rosa')
    L.arbusto((0.13, -0.33, z0), 0.045, 'verde')


L.principal(__file__, construir)
