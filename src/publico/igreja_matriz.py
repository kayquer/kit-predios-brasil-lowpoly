"""Igreja matriz de cidade do interior: nave branca com cunhais e cornijas ocre, frontão triangular, torre central
com sineira de arcos, coruchéu de quatro águas azul e cruz dourada, sacristia ao lado, escadaria e duas
palmeiras-imperiais no adro."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['ocre'] = '#d8a548'            # cunhais, cornijas e molduras
L.PALETA['azul_colonial'] = '#2f5f9e'   # coruchéu e caixilhos


def arco(face, plano, u, z0, larg, alt, cor, esp=0.012):
    """Vão em arco pleno (retângulo + meio círculo) encostado numa fachada."""
    zc = z0 + alt - larg / 2
    if face == 'frente':
        L.caixa((larg, esp, zc - z0), (u, plano - esp / 2, z0), cor)
        L.cilindro(larg / 2, esp, (u, plano, zc), cor, lados=6, rot=(90, 0, 0))
    elif face == 'tras':
        L.caixa((larg, esp, zc - z0), (u, plano + esp / 2, z0), cor)
        L.cilindro(larg / 2, esp, (u, plano, zc), cor, lados=6, rot=(-90, 0, 0))
    elif face == 'direita':
        L.caixa((esp, larg, zc - z0), (plano + esp / 2, u, z0), cor)
        L.cilindro(larg / 2, esp, (plano, u, zc), cor, lados=6, rot=(0, 90, 0))
    else:
        L.caixa((esp, larg, zc - z0), (plano - esp / 2, u, z0), cor)
        L.cilindro(larg / 2, esp, (plano, u, zc), cor, lados=6, rot=(0, -90, 0))


def palmeira(x, y, z, h=0.62):
    L.cilindro(0.022, h, (x, y, z), 'pedra', lados=5, r_topo=0.016)
    L.cilindro(0.02, 0.08, (x, y, z + h), 'verde_escuro', lados=5)          # palmito
    L.esfera(0.15, (x, y, z + h + 0.07), 'verde', escala=(1, 1, 0.32))
    L.esfera(0.07, (x, y, z + h + 0.1), 'verde_escuro', escala=(1, 1, 0.9))


def construir():
    z0 = 0.02
    L.caixa((1.08, 1.38, z0), (0, 0, 0), 'pedra')                         # adro de pedra
    z1 = z0 + 0.04
    NX, ND, NH, ny = 0.62, 0.84, 0.56, 0.24
    yf = ny - ND / 2                                                       # fachada da nave

    # Nave: paredes brancas, barrado, cunhais e cornija ocre, telhado de duas águas
    L.caixa((NX, ND, NH), (0, ny, z1), 'parede', chanfro=0.008)
    L.caixa((NX + 0.012, ND + 0.012, 0.05), (0, ny, z1), 'ocre')
    for sx in (-1, 1):
        for yy in (yf + 0.02, ny + ND / 2 - 0.02):
            L.caixa((0.05, 0.05, NH), (sx * (NX / 2 - 0.015), yy, z1), 'ocre')
    L.caixa((NX + 0.04, ND + 0.03, 0.035), (0, ny, z1 + NH - 0.035), 'ocre')
    L.telhado(NX, ND, 0.24, (0, ny, z1 + NH), 'terracota', beiral=0.035, eixo='Y')

    # Fachada: parede da frente mais grossa e frontão com moldura ocre
    fy = yf - 0.03
    L.caixa((NX + 0.05, 0.08, NH), (0, fy, z1), 'parede')
    L.caixa((NX + 0.08, 0.1, 0.035), (0, fy, z1 + NH - 0.035), 'ocre')
    L.prisma([(-NX / 2 - 0.04, 0), (NX / 2 + 0.04, 0), (0, 0.31)], 0.07, (0, fy, z1 + NH), 'ocre', eixo='Y')
    L.prisma([(-NX / 2 - 0.01, 0), (NX / 2 + 0.01, 0), (0, 0.27)], 0.08, (0, fy, z1 + NH), 'parede', eixo='Y')
    ff = fy - 0.04                                                         # plano da fachada
    for sx in (-1, 1):
        x = sx * 0.21
        L.caixa((0.04, 0.012, NH - 0.05), (sx * (NX / 2 + 0.005), ff - 0.006, z1 + 0.05), 'ocre')   # cunhal
        arco('frente', ff, x, z1 + 0.05, 0.1, 0.2, 'ocre', esp=0.008)                              # moldura
        arco('frente', ff - 0.008, x, z1 + 0.05, 0.08, 0.185, 'madeira_escura', esp=0.006)          # porta
        L.caixa((0.08, 0.008, 0.1), (x, ff - 0.004, z1 + 0.33), 'ocre')                            # janela do coro
        L.caixa((0.06, 0.008, 0.08), (x, ff - 0.01, z1 + 0.34), 'azul_colonial')

    # Torre central saindo da fachada
    TW, TH = 0.26, 1.12
    ty = ff - TW / 2 + 0.06
    tf, td = ty - TW / 2, ty + TW / 2
    L.caixa((TW, TW, TH), (0, ty, z1), 'parede', chanfro=0.008)
    eb0, eb1 = tf - 0.03, ny + ND / 2 + 0.02                               # embasamento sob nave e torre
    L.caixa((NX + 0.06, eb1 - eb0, z1 - z0), (0, (eb0 + eb1) / 2, z0), 'concreto')
    for sx in (-1, 1):
        for yy in (tf + 0.015, td - 0.015):
            L.caixa((0.04, 0.04, TH), (sx * (TW / 2 - 0.012), yy, z1), 'ocre')
    for zz in (NH - 0.035, 0.86):
        L.caixa((TW + 0.04, TW + 0.04, 0.035), (0, ty, z1 + zz), 'ocre')
    L.caixa((TW + 0.06, TW + 0.06, 0.04), (0, ty, z1 + TH), 'ocre')
    # portada principal, óculo e janela
    arco('frente', tf, 0, z1, 0.15, 0.29, 'ocre', esp=0.01)
    arco('frente', tf - 0.01, 0, z1, 0.12, 0.27, 'madeira_escura', esp=0.006)
    L.cilindro(0.045, 0.012, (0, tf, z1 + 0.42), 'ocre', lados=8, rot=(90, 0, 0))
    L.cilindro(0.032, 0.008, (0, tf - 0.012, z1 + 0.42), 'azul_colonial', lados=8, rot=(90, 0, 0))
    arco('frente', tf, 0, z1 + 0.63, 0.08, 0.17, 'azul_colonial', esp=0.01)
    arco('direita', TW / 2, ty, z1 + 0.63, 0.08, 0.17, 'azul_colonial', esp=0.01)
    # sineira: vãos em arco nas quatro faces e sino
    zs = z1 + 0.9
    arco('frente', tf, 0, zs, 0.12, 0.19, 'escuro', esp=0.01)
    arco('tras', td, 0, zs, 0.12, 0.19, 'escuro', esp=0.01)
    arco('direita', TW / 2, ty, zs, 0.12, 0.19, 'escuro', esp=0.01)
    arco('esquerda', -TW / 2, ty, zs, 0.12, 0.19, 'escuro', esp=0.01)
    # coruchéu de quatro águas, pináculos e cruz
    zt = z1 + TH + 0.04
    L.cilindro(TW * 0.62, 0.38, (0, ty, zt), 'azul_colonial', lados=4, r_topo=0, rot=(0, 0, 45))
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.cilindro(0.022, 0.09, (sx * (TW / 2 + 0.005), ty + sy * (TW / 2 + 0.005), zt), 'ocre', lados=4,
                       r_topo=0, rot=(0, 0, 45))
    L.caixa((0.014, 0.014, 0.14), (0, ty, zt + 0.36), 'dourado')
    L.caixa((0.07, 0.014, 0.014), (0, ty, zt + 0.45), 'dourado')
    # escadaria
    for i in range(3):
        L.caixa((0.34 - i * 0.04, 0.045, (z1 - z0) * (i + 1) / 3), (0, eb0 - 0.135 + 0.0225 + i * 0.045, z0), 'concreto')

    # Lado direito (+X): janelas altas em arco e porta lateral
    dx = NX / 2
    for yy in (ny - 0.12, ny + 0.12):
        arco('direita', dx, yy, z1 + 0.22, 0.1, 0.22, 'ocre', esp=0.008)
        arco('direita', dx + 0.008, yy, z1 + 0.23, 0.075, 0.2, 'azul_colonial', esp=0.006)
    arco('direita', dx, yf + 0.13, z1, 0.1, 0.2, 'madeira_escura', esp=0.01)
    # Sacristia baixa nos fundos, à direita
    sx0, sy0, sw, sd, sh = dx + 0.085, ny + 0.27, 0.17, 0.3, 0.3
    L.caixa((sw, sd, sh), (sx0, sy0, z1), 'parede', chanfro=0.006)
    L.caixa((sw + 0.01, sd + 0.01, 0.04), (sx0, sy0, z1), 'ocre')
    L.telhado(sw, sd, 0.1, (sx0, sy0, z1 + sh), 'terracota', beiral=0.025, eixo='Y')
    L.caixa((0.008, 0.08, 0.1), (sx0 + sw / 2 + 0.004, sy0, z1 + 0.14), 'azul_colonial')
    # Esquerda e fundos: janelas simples
    for yy in (ny - 0.12, ny + 0.12):
        L.caixa((0.01, 0.08, 0.16), (-dx - 0.005, yy, z1 + 0.24), 'azul_colonial')

    # Palmeiras-imperiais e canteiros no adro
    for sx in (-1, 1):
        L.caixa((0.12, 0.12, 0.03), (sx * 0.4, -0.52, z0), 'concreto')
        palmeira(sx * 0.4, -0.52, z0 + 0.03)


L.principal(__file__, construir)
