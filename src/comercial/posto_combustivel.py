"""Posto de combustível de bandeira branca: cobertura plana grande sobre quatro pilares, duas ilhas de bombas, loja de
conveniência com vitrine, calibrador, totem de faixas de cor sem texto nem preços, piso de concreto e um carro
abastecendo."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['petroleo'] = '#1f7a80'          # faixa da cobertura (sem bandeira)


def carro(x, y, z, cor):
    """Carro popular de lado (frente para +X)."""
    L.caixa((0.28, 0.13, 0.06), (x, y, z + 0.025), cor, chanfro=0.008)
    L.caixa((0.15, 0.12, 0.05), (x - 0.02, y, z + 0.085), cor)
    L.caixa((0.152, 0.122, 0.03), (x - 0.02, y, z + 0.095), 'vidro_escuro')
    for dx in (-0.09, 0.09):
        for s in (-1, 1):
            L.cilindro(0.025, 0.02, (x + dx, y + s * 0.055, z + 0.025), 'escuro', lados=8, rot=(-90 * s, 0, 0))


def bomba(x, y, z):
    L.caixa((0.07, 0.045, 0.15), (x, y, z), 'parede', chanfro=0.004)
    L.caixa((0.072, 0.047, 0.03), (x, y, z + 0.02), 'petroleo')
    L.caixa((0.04, 0.006, 0.03), (x, y - 0.025, z + 0.1), 'escuro')            # visor (sem números)
    L.caixa((0.04, 0.006, 0.03), (x, y + 0.025, z + 0.1), 'escuro')


def construir():
    z0 = 0.012
    L.caixa((1.48, 1.18, z0), (0, 0, 0), 'concreto')
    L.caixa((1.48, 0.06, 0.01), (0, -0.56, z0), 'grama')
    L.caixa((0.08, 1.0, 0.01), (-0.7, 0.03, z0), 'grama')

    # Cobertura plana sobre quatro pilares
    cx, cy, cw, cd, zc = -0.12, -0.12, 0.92, 0.62, 0.44
    for sx in (-1, 1):
        for sy in (-1, 1):
            L.caixa((0.045, 0.045, zc - z0 + 0.02), (cx + sx * 0.3, cy + sy * 0.15, z0), 'parede')
    L.caixa((cw, cd, 0.08), (cx, cy, zc), 'parede', chanfro=0.006)
    L.caixa((cw + 0.006, cd + 0.006, 0.035), (cx, cy, zc + 0.012), 'petroleo')
    L.caixa((cw + 0.008, cd + 0.008, 0.008), (cx, cy, zc + 0.052), 'concreto_escuro')
    L.caixa((cw - 0.04, cd - 0.04, 0.006), (cx, cy, zc - 0.006), 'branco')       # forro com luminárias
    # Ilhas de bombas
    for iy in (cy - 0.15, cy + 0.15):
        L.caixa((0.5, 0.09, 0.025), (cx, iy, z0), 'concreto_escuro')
        L.caixa((0.504, 0.094, 0.008), (cx, iy, z0 + 0.025), 'amarelo')
        for x in (cx - 0.13, cx + 0.13):
            bomba(x, iy, z0 + 0.033)
    carro(cx + 0.02, cy - 0.3, z0, 'vermelho')

    # Loja de conveniência nos fundos, à direita
    lx, ly, lw, ld, lh = 0.38, 0.33, 0.62, 0.42, 0.28
    yf = ly - ld / 2
    L.caixa((lw, ld, lh), (lx, ly, z0), 'parede', chanfro=0.006)
    L.caixa((lw + 0.02, ld + 0.02, 0.05), (lx, ly, z0 + lh), 'petroleo')
    L.caixa((lw + 0.024, ld + 0.024, 0.012), (lx, ly, z0 + lh + 0.05), 'concreto_escuro')
    L.caixa((lw - 0.08, 0.012, 0.17), (lx - 0.02, yf - 0.006, z0 + 0.03), 'vidro')
    L.caixa((0.1, 0.014, 0.19), (lx + 0.18, yf - 0.007, z0 + 0.02), 'vidro_escuro')   # porta
    L.caixa((lw - 0.04, 0.14, 0.016), (lx, yf - 0.07, z0 + 0.24), 'parede')         # marquise
    L.janelas('direita', lx + lw / 2, z0 + 0.18, ly - 0.08, ly + 0.08, 1, 0.12, 0.08, 'vidro')
    L.caixa((0.08, 0.05, 0.06), (lx + lw / 2 + 0.025, ly + 0.12, z0 + 0.17), 'pvc')  # ar-condicionado
    L.caixa((0.14, 0.12, 0.08), (lx - 0.15, ly + 0.05, z0 + lh + 0.062), 'metal')   # condensadora

    # Totem de faixas na esquina da frente e calibrador
    tx, ty = -0.64, -0.46
    L.caixa((0.1, 0.04, 0.56), (tx, ty, z0), 'parede', chanfro=0.004)
    L.caixa((0.104, 0.044, 0.08), (tx, ty, z0 + 0.44), 'petroleo')
    for k in range(3):
        L.caixa((0.07, 0.046, 0.04), (tx, ty, z0 + 0.22 + k * 0.065), 'escuro')
    L.caixa((0.03, 0.03, 0.12), (0.12, -0.42, z0), 'amarelo')                      # calibrador
    L.caixa((0.05, 0.04, 0.05), (0.12, -0.42, z0 + 0.12), 'vermelho')


L.principal(__file__, construir)
