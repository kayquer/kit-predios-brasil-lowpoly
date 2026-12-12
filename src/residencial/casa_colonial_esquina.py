"""Sobrado colonial de esquina do centro histórico: canto chanfrado com porta, paredes caiadas, portas altas azuis com
bandeira no térreo, janelas com balcão de ferro no andar de cima, cantaria de pedra, cimalha e telhado de quatro
águas de telha colonial com beiral, sobre calçada de pedra."""
import math
import os
import sys

import bmesh

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['azul_colonial'] = '#2f5f9e'
L.PALETA['cantaria'] = '#b7ad99'

X0, X1, Y0, Y1, C = -0.56, 0.56, -0.40, 0.45, 0.2      # planta com o canto da frente direita chanfrado


def planta(e=0.0):
    """Contorno da planta afastado `e` para fora (chanfro em (X1, Y0))."""
    k = e * (math.sqrt(2) - 1)
    return [(X0 - e, Y0 - e), (X1 - C + k, Y0 - e), (X1 + e, Y0 + C - k), (X1 + e, Y1 + e), (X0 - e, Y1 + e)]


def telhado_chanfrado(z, alt, beiral, cor):
    """Telhado de quatro águas sobre a planta chanfrada: o chanfro vira uma água triangular."""
    base = planta(beiral)
    cy = (Y0 + Y1) / 2
    meia = (Y1 - Y0) / 2 + beiral
    bm = bmesh.new()
    v = [bm.verts.new((x, y, z)) for (x, y) in base]
    c1 = bm.verts.new((X0 - beiral + meia, cy, z + alt))
    c2 = bm.verts.new((X1 + beiral - meia, cy, z + alt))
    bm.faces.new((v[0], v[1], c2, c1))
    bm.faces.new((v[1], v[2], c2))
    bm.faces.new((v[2], v[3], c2))
    bm.faces.new((v[3], v[4], c1, c2))
    bm.faces.new((v[4], v[0], c1))
    bm.faces.new(list(reversed(v)))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return L._objeto(bm, cor, 'telhado')


FACES = {
    # centro na parede, tangente (sentido de u), normal para fora, ângulo da caixa em Z
    'frente': ((X0 + X1 - C) / 2, Y0, (1, 0), (0, -1), 0),
    'direita': (X1, (Y0 + C + Y1) / 2, (0, 1), (1, 0), 90),
    'chanfro': (X1 - C / 2, Y0 + C / 2, (0.7071, 0.7071), (0.7071, -0.7071), 45),
}


def peca(face, u, z, larg, alt, esp, cor, off=0.0):
    cx, cy, t, n, ang = FACES[face]
    d = off + esp / 2
    pos = (cx + t[0] * u + n[0] * d, cy + t[1] * u + n[1] * d, z)
    return L.caixa((larg, esp, alt), pos, cor, rot=(0, 0, ang))


def porta(face, u, z):
    peca(face, u, z, 0.13, 0.27, 0.012, 'cantaria')
    peca(face, u, z, 0.1, 0.2, 0.008, 'azul_colonial', off=0.012)
    peca(face, u, z + 0.205, 0.1, 0.05, 0.006, 'vidro_escuro', off=0.012)


def sacada(face, u, z):
    peca(face, u, z - 0.01, 0.13, 0.25, 0.012, 'cantaria')
    peca(face, u, z, 0.1, 0.2, 0.008, 'azul_colonial', off=0.012)
    peca(face, u, z - 0.02, 0.16, 0.016, 0.07, 'cantaria')                 # laje do balcão
    peca(face, u, z + 0.08, 0.16, 0.01, 0.006, 'grade', off=0.062)          # corrimão
    for k in (-0.07, -0.025, 0.025, 0.07):
        peca(face, u + k, z - 0.004, 0.006, 0.085, 0.006, 'grade', off=0.062)


def construir():
    z0 = 0.015
    L.caixa((1.28, 1.08, z0), (0, 0, 0), 'pedra')                          # calçada de pedra
    zb = z0 + 0.04
    H = 0.66
    L.prisma(planta(0.012), zb - z0, (0, 0, z0), 'cantaria', eixo='Z')       # embasamento
    L.prisma(planta(), H, (0, 0, zb), 'parede', eixo='Z', chanfro=0.006)
    L.prisma(planta(0.008), 0.05, (0, 0, zb), 'azul_colonial', eixo='Z')     # barrado
    L.prisma(planta(0.006), 0.022, (0, 0, zb + 0.33), 'creme', eixo='Z')     # friso entre andares
    L.prisma(planta(0.02), 0.035, (0, 0, zb + H - 0.035), 'creme', eixo='Z')  # cimalha
    for (x, y, ang) in ((X0, Y0, 0), (X0, Y1, 0), (X1, Y1, 0), (X1 - C, Y0, 22.5), (X1, Y0 + C, 67.5)):  # cunhais
        L.caixa((0.045, 0.045, H - 0.05), (x, y, zb + 0.05), 'cantaria', rot=(0, 0, ang))
    telhado_chanfrado(zb + H, 0.2, 0.08, 'terracota')
    # Portas altas no térreo, porta da esquina no chanfro e balcões no andar de cima
    for u in (-0.36, -0.12, 0.12):
        porta('frente', u, zb)
        sacada('frente', u, zb + 0.4)
    porta('chanfro', 0, zb)
    sacada('chanfro', 0, zb + 0.4)
    for u in (-0.18, 0.12):
        porta('direita', u, zb)
        sacada('direita', u, zb + 0.4)
    # Lado esquerdo e fundos: janelas simples
    for x in (-0.25, 0.2):
        L.caixa((0.1, 0.01, 0.17), (x, Y1 + 0.005, zb + 0.42), 'azul_colonial')
    L.caixa((0.01, 0.1, 0.17), (X0 - 0.005, 0.05, zb + 0.42), 'azul_colonial')


L.principal(__file__, construir)
