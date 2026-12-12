"""Vila operária: fileira de quatro casinhas térreas geminadas coladas na calçada, cada uma de uma cor, com porta e
janela gradeada, platibanda com frisos e frontãozinho, pilastras brancas separando as casas, telhado contínuo de
telha de barro e uma chaminé de tijolo para cada casa."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    z0 = 0.012
    L.caixa((1.68, 0.78, z0), (0, 0, 0), 'piso')
    L.caixa((1.68, 0.12, 0.012), (0, -0.33, z0), 'concreto')                      # calçada
    zc = z0 + 0.012
    n, cw = 4, 0.4
    W = n * cw
    bd, bh, by = 0.5, 0.3, 0.02
    yf = by - bd / 2
    L.caixa((W, bd, bh), (0, by, zc), 'parede', chanfro=0.006)
    L.telhado(W, bd - 0.02, 0.17, (0, by + 0.01, zc + bh), 'terracota', beiral=0.04)
    cores = ('rosa_pastel', 'amarelo_pastel', 'verde_agua', 'azul_pastel')
    ph = 0.42                                                                        # altura da platibanda
    for i in range(n):
        x = -W / 2 + cw / 2 + i * cw
        cor = cores[i]
        # fachada própria com platibanda, barrado e frontãozinho
        L.caixa((cw, 0.04, ph - 0.01), (x, yf - 0.02, zc), cor)
        L.caixa((cw + 0.004, 0.046, 0.06), (x, yf - 0.02, zc), 'concreto_escuro')
        L.caixa((cw + 0.004, 0.05, 0.02), (x, yf - 0.02, zc + bh), 'parede')         # friso
        L.caixa((cw + 0.004, 0.05, 0.02), (x, yf - 0.02, zc + ph - 0.02), 'parede')  # coroamento
        L.prisma([(-0.09, 0), (0.09, 0), (0, 0.05)], 0.04, (x, yf - 0.02, zc + ph), 'parede', eixo='Y')
        L.prisma([(-0.06, 0), (0.06, 0), (0, 0.032)], 0.044, (x, yf - 0.02, zc + ph + 0.006), cor, eixo='Y')
        yy = yf - 0.04
        # porta com degrau
        dx = x - 0.09 if i % 2 == 0 else x + 0.09
        wx = x + 0.07 if i % 2 == 0 else x - 0.07
        L.placa(0.1, 0.21, (dx, yy, zc + 0.105), 'parede', 'frente', espessura=0.008)
        L.placa(0.08, 0.2, (dx, yy - 0.008, zc + 0.1), 'madeira' if i % 2 else 'madeira_escura', 'frente',
                espessura=0.008)
        L.caixa((0.12, 0.04, 0.012), (dx, yy - 0.02, zc), 'concreto')
        # janela com grade
        L.placa(0.15, 0.13, (wx, yy, zc + 0.19), 'parede', 'frente', espessura=0.008)
        L.placa(0.12, 0.11, (wx, yy - 0.008, zc + 0.19), 'vidro_escuro', 'frente', espessura=0.006)
        for k in (-0.04, 0.0, 0.04):
            L.placa(0.008, 0.11, (wx + k, yy - 0.014, zc + 0.19), 'grade', 'frente', espessura=0.006)
        # chaminé de tijolo no telhado, atrás da platibanda
        L.caixa((0.06, 0.06, 0.24), (x + 0.1, by + 0.08, zc + bh), 'tijolo')
        L.caixa((0.07, 0.07, 0.015), (x + 0.1, by + 0.08, zc + bh + 0.24), 'concreto_escuro')
    for i in range(n + 1):                                                           # pilastras
        x = -W / 2 + i * cw
        x = min(max(x, -W / 2 + 0.011), W / 2 - 0.011)
        L.caixa((0.03, 0.054, ph + 0.012), (x, yf - 0.02, zc), 'parede')
    # Lado direito: janela e muro do quintal dos fundos
    L.placa(0.12, 0.11, (W / 2, by + 0.05, zc + 0.19), 'vidro_escuro', 'direita', espessura=0.01)
    L.caixa((W, 0.03, 0.14), (0, 0.375, z0), 'muro')
    # Vasos na janela da primeira casa e jardineira na calçada
    L.caixa((0.14, 0.04, 0.025), (-W / 2 + cw / 2 + 0.07, yf - 0.065, zc + 0.115), 'tijolo')
    L.arbusto((-W / 2 + cw / 2 + 0.04, yf - 0.065, zc + 0.14), 0.028, 'flor_rosa')
    L.arbusto((-W / 2 + cw / 2 + 0.1, yf - 0.065, zc + 0.14), 0.028, 'verde')


L.principal(__file__, construir)
