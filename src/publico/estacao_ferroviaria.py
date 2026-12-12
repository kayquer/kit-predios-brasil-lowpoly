"""Estação ferroviária antiga do interior: prédio amarelo com cunhais brancos e telhado de quatro águas, corpo central
com frontão e relógio sem números, plataforma com cobertura sobre colunas de ferro verdes e lambrequim recortado,
armazém de tijolo ao lado, caixa d'água de locomotiva e trilhos com dormentes na frente."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['amarelo_estacao'] = '#e9c46a'


def arco_frente(plano, u, z0, larg, alt, cor, esp=0.01):
    zc = z0 + alt - larg / 2
    L.caixa((larg, esp, zc - z0), (u, plano - esp / 2, z0), cor)
    L.cilindro(larg / 2, esp, (u, plano, zc), cor, lados=6, rot=(90, 0, 0))


def construir():
    z0 = 0.01
    L.caixa((1.78, 0.98, z0), (0, 0, 0), 'terra')
    # Leito da ferrovia: brita, dormentes e dois trilhos
    ty = -0.38
    L.caixa((1.78, 0.2, 0.018), (0, ty, z0), 'pedra')
    for i in range(12):
        L.caixa((0.045, 0.17, 0.012), (-0.836 + i * 0.152, ty, z0 + 0.018), 'madeira_escura')
    for s in (-1, 1):
        L.caixa((1.78, 0.014, 0.018), (0, ty + s * 0.05, z0 + 0.03), 'metal_escuro')

    # Plataforma
    zp = z0 + 0.07
    py0, py1 = -0.25, 0.08
    L.caixa((1.7, py1 - py0, zp - z0), (0, (py0 + py1) / 2, z0), 'concreto')
    L.caixa((1.704, 0.03, 0.014), (0, py0 + 0.012, zp - 0.012), 'parede')

    # Prédio da estação
    bw, bd, bh, by = 0.9, 0.36, 0.3, 0.26
    yf = by - bd / 2
    L.caixa((bw, bd, bh), (0, by, zp), 'amarelo_estacao', chanfro=0.008)
    L.caixa((bw + 0.012, bd + 0.012, 0.05), (0, by, zp), 'terracota_escura')       # barra
    L.caixa((bw + 0.03, bd + 0.03, 0.03), (0, by, zp + bh - 0.03), 'parede')       # cimalha
    for sx in (-1, 1):
        for yy in (yf + 0.015, by + bd / 2 - 0.015):
            L.caixa((0.04, 0.04, bh), (sx * (bw / 2 - 0.012), yy, zp), 'parede')
    L.telhado4(bw, bd, 0.17, (0, by, zp + bh), 'terracota', beiral=0.05)
    for x in (-0.33, -0.18, 0.18, 0.33):                                            # portas em arco
        arco_frente(yf, x, zp, 0.08, 0.2, 'parede', esp=0.008)
        arco_frente(yf - 0.008, x, zp, 0.06, 0.185, 'verde_escuro', esp=0.006)
    L.janelas('direita', bw / 2, zp + 0.16, by - 0.1, by + 0.1, 2, 0.07, 0.11, 'verde_escuro', moldura='parede')
    # Corpo central com frontão e relógio
    cw = 0.3
    L.caixa((cw, 0.05, bh + 0.08), (0, yf - 0.02, zp), 'amarelo_estacao')
    L.caixa((cw + 0.03, 0.07, 0.03), (0, yf - 0.02, zp + bh + 0.08), 'parede')
    L.prisma([(-cw / 2 - 0.015, 0), (cw / 2 + 0.015, 0), (0, 0.12)], 0.07, (0, yf - 0.02, zp + bh + 0.11), 'parede',
             eixo='Y')
    L.prisma([(-cw / 2 + 0.01, 0), (cw / 2 - 0.01, 0), (0, 0.09)], 0.074, (0, yf - 0.02, zp + bh + 0.115),
             'amarelo_estacao', eixo='Y')
    arco_frente(yf - 0.045, 0, zp, 0.12, 0.25, 'parede', esp=0.008)
    arco_frente(yf - 0.053, 0, zp, 0.1, 0.235, 'verde_escuro', esp=0.006)
    zr = zp + bh + 0.02
    L.cilindro(0.05, 0.012, (0, yf - 0.045, zr), 'verde_escuro', lados=10, rot=(90, 0, 0))
    L.cilindro(0.04, 0.008, (0, yf - 0.057, zr), 'branco', lados=10, rot=(90, 0, 0))
    L.caixa((0.005, 0.004, 0.032), (0, yf - 0.062, zr), 'escuro')                   # ponteiros
    L.caixa((0.024, 0.004, 0.005), (0.012, yf - 0.062, zr), 'escuro')

    # Cobertura da plataforma: chapa inclinada, colunas de ferro, mãos-francesas e lambrequim
    cx0, cx1 = -0.62, 0.62
    zc = zp + 0.21
    cy0, cy1 = py0 + 0.02, yf - 0.05
    L.prisma([(cy0, zc), (cy1, zc + 0.05), (cy1, zc + 0.068), (cy0, zc + 0.018)], cx1 - cx0, (0, 0, 0),
             'fibrocimento', eixo='X')
    for x in (-0.55, -0.18, 0.18, 0.55):
        L.cilindro(0.014, zc - zp, (x, cy0 + 0.07, zp), 'verde_escuro', lados=6)
        L.cano((x, cy0 + 0.07, zc - 0.07), (x, cy0 + 0.17, zc + 0.02), 0.007, 'verde_escuro', lados=4)
        L.cano((x, cy0 + 0.07, zc - 0.07), (x, cy0 - 0.0, zc), 0.007, 'verde_escuro', lados=4)
    dentes = []
    n, alt = 16, 0.035
    for i in range(n + 1):
        x = cx0 + (cx1 - cx0) * i / n
        dentes.append((x, zc - alt + 0.012))
        if i < n:
            dentes.append((x + (cx1 - cx0) / (2 * n), zc - alt * 0.35 + 0.012))
    perfil = [(cx1, zc + 0.02), (cx0, zc + 0.02)] + dentes
    L.prisma(perfil, 0.012, (0, cy0 - 0.004, 0), 'parede', eixo='Y')

    # Armazém de tijolo à esquerda
    ax, aw, ad, ah = -0.71, 0.26, 0.32, 0.24
    L.caixa((aw, ad, ah), (ax, by, zp), 'tijolo', chanfro=0.006)
    L.telhado(aw, ad, 0.09, (ax, by, zp + ah), 'terracota', beiral=0.03, eixo='Y')
    L.placa(0.15, 0.17, (ax, by - ad / 2, zp + 0.085), 'madeira', 'frente', espessura=0.012)
    L.caixa((0.2, 0.08, 0.04), (ax - 0.02, by - ad / 2 - 0.06, zp), 'madeira_clara')   # caixotes
    L.caixa((0.08, 0.07, 0.04), (ax + 0.03, by - ad / 2 - 0.06, zp + 0.04), 'madeira_clara')

    # Caixa d'água de locomotiva à direita
    wx, wy, wh = 0.72, 0.28, 0.34
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.caixa((0.018, 0.018, wh), (wx + sx * 0.06, wy + sy * 0.06, zp), 'madeira_escura')
    L.cilindro(0.1, 0.14, (wx, wy, zp + wh), 'ferrugem', lados=10)
    L.cilindro(0.106, 0.05, (wx, wy, zp + wh + 0.14), 'metal_escuro', lados=10, r_topo=0.02)
    L.cano((wx - 0.05, wy - 0.08, zp + wh + 0.04), (wx - 0.05, wy - 0.24, zp + wh - 0.05), 0.016,
           'metal_escuro', lados=6)


L.principal(__file__, construir)
