"""Prefeitura neoclássica de dois andares, rosa-antigo com cunhais e cimalhas brancas: pórtico central de quatro
colunas com frontão triangular, escadaria, platibanda com balaústres, mirante com cúpula no telhado e três mastros
com bandeiras de cor no jardim da frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['bandeira'] = '#1f9a48'
L.PALETA['rosa_paco'] = '#e3a196'        # rosa-antigo das fachadas do século XIX


def mastro(x, y, z, h, cores):
    L.cano((x, y, z), (x, y, z + h), 0.006, 'metal', lados=4)
    fw, fh = 0.12, 0.08
    for k, cor in enumerate(cores):
        L.caixa((fw, 0.005, fh / len(cores)), (x + 0.008 + fw / 2, y, z + h - fh + k * fh / len(cores)), cor)


def construir():
    z0 = 0.015
    L.caixa((1.28, 1.08, z0), (0, 0, 0), 'piso')
    for sx in (-1, 1):
        L.caixa((0.42, 0.28, 0.008), (sx * 0.36, -0.38, z0), 'grama')
    z1 = z0 + 0.05
    bw, bd, bh, by = 1.0, 0.52, 0.52, 0.2
    yf, xd = by - bd / 2, bw / 2
    L.caixa((bw + 0.04, bd + 0.04, z1 - z0), (0, by, z0), 'granito')                   # embasamento
    L.caixa((bw, bd, bh), (0, by, z1), 'rosa_paco', chanfro=0.008)
    L.caixa((bw + 0.016, bd + 0.016, 0.025), (0, by, z1 + 0.25), 'parede')             # friso entre andares
    L.caixa((bw + 0.03, bd + 0.03, 0.035), (0, by, z1 + bh - 0.035), 'parede')         # cimalha
    for sx in (-1, 1):
        for yy in (yf + 0.015, by + bd / 2 - 0.015):
            L.caixa((0.045, 0.045, bh), (sx * (xd - 0.014), yy, z1), 'parede')       # cunhais
    # Platibanda com balaústres e telhado baixo
    zp = z1 + bh
    L.telhado4(bw - 0.08, bd - 0.08, 0.1, (0, by, zp), 'terracota', beiral=0.0)
    for (cx, cy, sx, sy) in ((0, yf + 0.012, bw + 0.02, 0.024), (0, by + bd / 2 - 0.012, bw + 0.02, 0.024),
                             (xd - 0.002, by, 0.024, bd - 0.02), (-xd + 0.002, by, 0.024, bd - 0.02)):
        L.caixa((sx, sy, 0.016), (cx, cy, zp), 'parede')
        L.caixa((sx + 0.006, sy + 0.006, 0.016), (cx, cy, zp + 0.06), 'parede')
    for i in range(10):
        x = -xd + 0.05 + i * (bw - 0.1) / 9
        L.caixa((0.016, 0.016, 0.046), (x, yf + 0.012, zp + 0.015), 'parede')
    for i in range(4):
        y = yf + 0.06 + i * (bd - 0.12) / 3
        L.caixa((0.016, 0.016, 0.046), (xd - 0.002, y, zp + 0.015), 'parede')
    # Mirante com cúpula no meio do telhado
    L.caixa((0.16, 0.16, 0.13), (0, by + 0.04, zp + 0.04), 'parede', chanfro=0.005)
    L.janelas('frente', by + 0.04 - 0.08, zp + 0.11, -0.05, 0.05, 2, 0.035, 0.06, 'vidro_escuro')
    L.janelas('direita', 0.08, zp + 0.11, by - 0.01, by + 0.09, 2, 0.035, 0.06, 'vidro_escuro')
    L.caixa((0.19, 0.19, 0.02), (0, by + 0.04, zp + 0.17), 'rosa_paco')
    L.cupula(0.085, (0, by + 0.04, zp + 0.19), 'verde_garrafa', lados=8, aneis=2)
    L.caixa((0.01, 0.01, 0.06), (0, by + 0.04, zp + 0.27), 'dourado')

    # Janelas dos dois andares (frente e lado direito)
    for zz in (z1 + 0.12, z1 + 0.38):
        for (a, b) in ((-xd + 0.06, -0.2), (0.2, xd - 0.06)):
            L.janelas('frente', yf, zz, a, b, 2, 0.075, 0.15, 'vidro_escuro')
            L.janelas('frente', yf, zz + 0.09, a, b, 2, 0.1, 0.022, 'parede')        # vergas
        L.janelas('direita', xd, zz, yf + 0.08, by + bd / 2 - 0.08, 3, 0.075, 0.15, 'vidro_escuro')
        L.janelas('direita', xd, zz + 0.09, yf + 0.08, by + bd / 2 - 0.08, 3, 0.1, 0.022, 'parede')

    # Pórtico: escadaria, quatro colunas, entablamento e frontão
    pw, pd = 0.4, 0.16
    py = yf - pd / 2
    L.caixa((pw + 0.04, pd, z1 - z0), (0, py, z0), 'granito')
    for i in range(3):
        L.caixa((pw + 0.04, 0.035, (z1 - z0) * (3 - i) / 4), (0, yf - pd - 0.0175 - i * 0.035, z0), 'granito')
    zt = z1 + 0.48
    for x in (-0.17, -0.06, 0.06, 0.17):
        L.cilindro(0.026, 0.02, (x, py - 0.03, z1), 'parede', lados=4, rot=(0, 0, 45))   # base
        L.cilindro(0.021, zt - z1, (x, py - 0.03, z1), 'parede', lados=8)
    L.caixa((pw + 0.02, pd + 0.02, 0.055), (0, py + 0.005, zt), 'parede')
    L.prisma([(-pw / 2 - 0.02, 0), (pw / 2 + 0.02, 0), (0, 0.15)], pd + 0.02, (0, py + 0.005, zt + 0.055),
             'parede', eixo='Y')
    L.prisma([(-pw / 2 + 0.02, 0), (pw / 2 - 0.02, 0), (0, 0.11)], 0.01, (0, py - pd / 2 - 0.009, zt + 0.065),
             'rosa_paco', eixo='Y')
    L.placa(0.16, 0.26, (0, yf, z1 + 0.13), 'madeira_escura', 'frente', espessura=0.012)  # portada
    L.placa(0.14, 0.1, (0, yf, z1 + 0.38), 'vidro_escuro', 'frente', espessura=0.012)

    # Três mastros com bandeiras no jardim
    for k, (x, cores) in enumerate(((0.18, ('bandeira', 'amarelo', 'bandeira')), (0.33, ('parede', 'vermelho')),
                                    (0.48, ('azul_policia', 'parede')))):
        mastro(x, -0.44, z0, 0.5, cores)
    L.arbusto((-0.4, -0.4, z0), 0.07, 'verde_escuro')
    L.arbusto((-0.25, -0.42, z0), 0.05, 'flor_rosa')


L.principal(__file__, construir)
