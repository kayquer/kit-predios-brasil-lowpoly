"""Edifício modernista dos anos 50 sobre pilotis: térreo livre com pilares redondos e hall de vidro, cinco andares
com brise-soleil vertical na fachada, empena lateral de pastilha com painel de azulejos geométricos, cobertura em
casca curva de concreto e jardim tropical em volta."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['azulejo_azul'] = '#2d5fa8'


def casca(x0, x1, y, comp, zb, flecha, esp, cor, n=8):
    """Casca curva de concreto (abóbada rasa) vencendo X de x0 a x1."""
    cx, a = (x0 + x1) / 2, (x1 - x0) / 2
    fora = [(cx - a * math.cos(math.pi * i / n), zb + flecha * math.sin(math.pi * i / n)) for i in range(n + 1)]
    dentro = [(cx - a * math.cos(math.pi * i / n), zb - esp + flecha * math.sin(math.pi * i / n))
              for i in range(n, -1, -1)]
    return L.prisma(fora + dentro, comp, (0, y, 0), cor, eixo='Y')


def construir():
    z0 = 0.015
    L.caixa((0.94, 0.88, z0), (0, 0, 0), 'piso')
    for (cx, cy, sx, sy) in ((-0.3, -0.33, 0.3, 0.18), (0.34, 0.3, 0.22, 0.24)):
        L.caixa((sx, sy, 0.01), (cx, cy, z0), 'grama')
    bw, bd, by = 0.84, 0.62, 0.06
    yf, xd = by - bd / 2, bw / 2
    zp = z0 + 0.22                                   # piso do primeiro andar
    nand, ha = 5, 0.2
    zt = zp + nand * ha

    # Pilotis e hall de vidro recuado
    for x in (-0.3, 0.0, 0.3):
        for y in (yf + 0.08, by + bd / 2 - 0.08):
            L.cilindro(0.028, zp - z0, (x, y, z0), 'concreto', lados=6)
    L.caixa((0.42, 0.28, zp - z0 - 0.02), (-0.08, by + 0.04, z0), 'vidro_escuro')
    L.caixa((0.43, 0.29, 0.02), (-0.08, by + 0.04, zp - 0.02), 'concreto')
    L.placa(0.1, 0.16, (-0.08, by - 0.1, z0 + 0.08), 'metal_escuro', 'frente', espessura=0.01)

    # Corpo dos andares
    L.caixa((bw, bd, nand * ha), (0, by, zp), 'parede', chanfro=0.008)
    L.caixa((bw + 0.01, bd + 0.01, 0.025), (0, by, zp), 'concreto')
    # Fachada: vidro atrás de um brise-soleil de lâminas verticais e lajes aparentes
    L.caixa((bw - 0.04, 0.01, nand * ha - 0.04), (0, yf - 0.005, zp + 0.02), 'vidro')
    for k in range(nand + 1):
        L.caixa((bw + 0.02, 0.07, 0.022), (0, yf - 0.035, zp + k * ha - (0.022 if k == nand else 0)), 'concreto')
    for i in range(9):
        x = -xd + 0.02 + i * (bw - 0.04) / 8
        L.caixa((0.014, 0.06, nand * ha - 0.02), (x, yf - 0.035, zp + 0.01), 'branco')
    # Lado direito: empena de pastilha com painel de azulejos
    L.caixa((0.012, bd - 0.02, nand * ha - 0.02), (xd + 0.006, by, zp + 0.01), 'pastilha')
    for i in range(4):
        for j in range(5):
            cor = 'azulejo_azul' if (i + j) % 2 == 0 else 'parede'
            L.caixa((0.014, 0.08, 0.08), (xd + 0.007, by - 0.15 + i * 0.1, zp + 0.3 + j * 0.1), cor)
    # Fundos e lado esquerdo: faixas de janelas
    for k in range(nand):
        z = zp + k * ha + 0.07
        L.caixa((bw - 0.1, 0.01, 0.09), (0, by + bd / 2 + 0.005, z), 'vidro_escuro')
        L.caixa((0.01, bd - 0.16, 0.09), (-xd - 0.005, by, z), 'vidro_escuro')

    # Cobertura: casca curva sobre a laje, casa de máquinas e caixa d'água
    L.caixa((bw + 0.02, bd + 0.02, 0.02), (0, by, zt), 'concreto')
    for x in (-0.36, 0.36):
        L.caixa((0.02, bd - 0.1, 0.05), (x, by, zt + 0.02), 'concreto')
    casca(-0.4, 0.4, by, bd - 0.06, zt + 0.07, 0.07, 0.018, 'concreto')
    L.caixa((0.22, 0.16, 0.1), (0.0, by + 0.12, zt + 0.02), 'concreto_escuro')


L.principal(__file__, construir)
