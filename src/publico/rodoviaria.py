"""Rodoviária de cidade pequena: prédio baixo de guichês e lanchonete, cobertura de concreto dobrada em zigue-zague
sobre a plataforma, pilares redondos, bancos, baias com faixa amarela, totem com relógio sem números e um ônibus
encostado."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def onibus(x, y, z):
    """Ônibus rodoviário de lado para a plataforma (frente para +X), sem texto."""
    c, lg, h = 0.64, 0.17, 0.2
    L.caixa((c, lg, h - 0.03), (x, y, z + 0.03), 'parede', chanfro=0.012)
    L.caixa((c + 0.004, lg + 0.004, 0.035), (x, y, z + 0.05), 'azul_policia')        # faixa
    L.caixa((c + 0.004, lg + 0.004, 0.012), (x, y, z + 0.09), 'laranja')
    L.caixa((c - 0.1, lg + 0.006, 0.06), (x - 0.03, y, z + 0.12), 'vidro_escuro')    # janelas
    L.caixa((0.008, lg - 0.03, 0.1), (x + c / 2, y, z + 0.08), 'vidro_escuro')        # para-brisa
    L.caixa((0.05, 0.006, 0.12), (x + c / 2 - 0.07, y - lg / 2 - 0.003, z + 0.035), 'vidro_escuro')  # porta
    for dx in (-c / 2 + 0.1, -c / 2 + 0.2, c / 2 - 0.12):
        for s in (-1, 1):
            L.cilindro(0.035, 0.03, (x + dx, y + s * (lg / 2 - 0.01), z + 0.035), 'escuro', lados=8,
                       rot=(-90 * s, 0, 0))


def construir():
    z0 = 0.015
    L.caixa((1.68, 1.08, z0), (0, 0, 0), 'asfalto')
    # Plataforma elevada e calçada
    py0, py1 = -0.32, 0.5
    L.caixa((1.5, py1 - py0, 0.03), (0, (py0 + py1) / 2, z0), 'piso')
    L.caixa((1.5, 0.02, 0.006), (0, py0 + 0.01, z0 + 0.03), 'amarelo')
    zp = z0 + 0.03
    for x in (-0.5, 0.0, 0.5):                                   # baias marcadas no asfalto
        L.caixa((0.012, 0.2, 0.003), (x - 0.25, py0 - 0.1, z0), 'amarelo')
    L.caixa((0.012, 0.2, 0.003), (0.75 - 0.0, py0 - 0.1, z0), 'amarelo')

    # Prédio dos guichês, no fundo
    BW, BD, BH, byy = 1.2, 0.34, 0.48, 0.3
    yf = byy - BD / 2
    L.caixa((BW, BD, BH), (-0.1, byy, zp), 'parede', chanfro=0.008)
    L.caixa((BW + 0.01, BD + 0.01, 0.05), (-0.1, byy, zp), 'concreto_escuro')
    L.caixa((BW + 0.02, BD + 0.02, 0.045), (-0.1, byy, zp + BH - 0.045), 'laranja')   # faixa do beiral
    L.caixa((BW + 0.01, BD + 0.01, 0.012), (-0.1, byy, zp + BH), 'concreto')
    L.caixa((0.16, 0.12, 0.1), (-0.45, byy + 0.05, zp + BH + 0.012), 'concreto_escuro')  # casa de máquinas
    L.cilindro(0.05, 0.06, (-0.2, byy + 0.06, zp + BH + 0.012), 'fibra_azul', lados=8, r_topo=0.056)
    L.janelas('frente', yf, zp + 0.15, -0.62, -0.14, 4, 0.09, 0.08, 'vidro', moldura='concreto_escuro')  # guichês
    L.placa(0.16, 0.18, (0.02, yf, zp + 0.09), 'vidro_escuro', 'frente')                                   # entrada
    L.placa(0.2, 0.17, (0.28, yf, zp + 0.085), 'ferro_enrolar', 'frente')                                  # lanchonete
    L.placa(0.22, 0.03, (0.28, yf, zp + 0.2), 'toldo_vermelho', 'frente', espessura=0.05)
    L.janelas('frente', yf, zp + 0.38, -0.62, 0.42, 7, 0.1, 0.06, 'vidro_escuro', moldura='concreto_escuro')
    L.janelas('direita', -0.1 + BW / 2, zp + 0.38, byy - 0.1, byy + 0.1, 2, 0.08, 0.06, 'vidro_escuro',
              moldura='concreto_escuro')
    L.janelas('direita', -0.1 + BW / 2, zp + 0.15, byy - 0.1, byy + 0.1, 2, 0.08, 0.07, 'vidro',
              moldura='concreto_escuro')

    # Cobertura dobrada em zigue-zague sobre a plataforma, apoiada no prédio e numa fila de pilares
    W, n, zb, f, esp = 1.38, 5, zp + 0.27, 0.06, 0.022
    topo = []
    for i in range(2 * n + 1):
        topo.append((-W / 2 + i * W / (2 * n), zb + (f if i % 2 else 0.0)))
    perfil = topo + [(x, z - esp) for (x, z) in reversed(topo)]
    cy0, cy1 = py0 - 0.04, yf + 0.02
    L.prisma(perfil, cy1 - cy0, (0, (cy0 + cy1) / 2, 0), 'branco', eixo='Y')
    for i in range(n + 1):
        x = -W / 2 + i * W / n
        x = max(min(x, W / 2 - 0.03), -W / 2 + 0.03)
        L.cilindro(0.022, zb - esp - zp, (x, py0 + 0.12, zp), 'concreto', lados=6)
    # Bancos na plataforma
    for x in (-0.45, -0.15, 0.45):
        L.caixa((0.18, 0.05, 0.012), (x, yf - 0.1, zp + 0.045), 'madeira')
        for dx in (-0.07, 0.07):
            L.caixa((0.012, 0.04, 0.045), (x + dx, yf - 0.1, zp), 'metal_escuro')

    # Totem com relógio (disco sem números) na ponta direita
    tx, ty = 0.77, py0 + 0.1
    L.caixa((0.1, 0.05, 0.61), (tx, ty, z0), 'concreto', chanfro=0.005)
    L.cilindro(0.04, 0.008, (tx, ty - 0.025, zp + 0.48), 'branco', lados=10, rot=(90, 0, 0))
    L.caixa((0.004, 0.004, 0.03), (tx, ty - 0.034, zp + 0.48), 'escuro')
    L.caixa((0.022, 0.004, 0.004), (tx + 0.011, ty - 0.034, zp + 0.48), 'escuro')
    L.caixa((0.104, 0.054, 0.04), (tx, ty, zp + 0.3), 'laranja')

    # Ônibus encostado na baia
    onibus(-0.25, py0 - 0.125, z0)


L.principal(__file__, construir)
