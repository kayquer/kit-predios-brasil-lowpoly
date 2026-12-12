"""Mercado municipal antigo: prédio ocre de pé-direito alto com arcada na fachada, pilastras e cimalha brancas,
frontão central, torrinhas nos cantos da frente, lanternim com janelas no telhado e caixotes de frutas na porta."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402

L.PALETA['ocre'] = '#d8a548'


def arco(face, plano, u, z0, larg, alt, cor, esp=0.012):
    """Vão em arco pleno (retângulo + meio círculo) encostado numa fachada."""
    zc = z0 + alt - larg / 2
    if face == 'frente':
        L.caixa((larg, esp, zc - z0), (u, plano - esp / 2, z0), cor)
        L.cilindro(larg / 2, esp, (u, plano, zc), cor, lados=6, rot=(90, 0, 0))
    else:
        L.caixa((esp, larg, zc - z0), (plano + esp / 2, u, z0), cor)
        L.cilindro(larg / 2, esp, (plano, u, zc), cor, lados=6, rot=(0, 90, 0))


def construir():
    z0 = 0.02
    L.caixa((1.58, 1.18, z0), (0, 0, 0), 'piso')
    BX, BD, BH, by = 1.36, 0.88, 0.42, 0.1
    yf, xd = by - BD / 2, BX / 2
    L.caixa((BX + 0.04, 0.06, 0.02), (0, yf - 0.03, z0), 'concreto')          # degrau corrido
    L.caixa((BX, BD, BH), (0, by, z0), 'ocre', chanfro=0.01)
    L.caixa((BX + 0.012, BD + 0.012, 0.05), (0, by, z0), 'parede')            # embasamento
    L.caixa((BX + 0.03, BD + 0.03, 0.035), (0, by, z0 + BH - 0.035), 'parede')  # cimalha
    # platibanda e telhado cerâmico baixo, com lanternim no meio
    zp = z0 + BH
    for (cx, cy, sx, sy) in ((0, yf + 0.015, BX, 0.03), (0, by + BD / 2 - 0.015, BX, 0.03),
                             (xd - 0.015, by, 0.03, BD - 0.06), (-xd + 0.015, by, 0.03, BD - 0.06)):
        L.caixa((sx, sy, 0.06), (cx, cy, zp), 'ocre')
    L.telhado(BX - 0.06, BD - 0.06, 0.14, (0, by, zp), 'terracota', beiral=0.0)
    LW, LD, LH = 0.92, 0.2, 0.2
    L.caixa((LW, LD, LH), (0, by, zp + 0.06), 'parede')
    for s in (-1, 1):
        L.janelas('frente' if s < 0 else 'tras', by + s * LD / 2, zp + 0.17, -LW / 2 + 0.04, LW / 2 - 0.04, 6,
                  0.1, 0.06, 'vidro_escuro')
    L.telhado(LW, LD, 0.07, (0, by, zp + 0.06 + LH), 'terracota', beiral=0.025)

    # Arcada da frente: vãos escuros com arquivolta branca e pilastras
    for x in (-0.465, -0.305, 0.305, 0.465):
        arco('frente', yf, x, z0 + 0.05, 0.13, 0.3, 'parede', esp=0.01)
        arco('frente', yf - 0.01, x, z0 + 0.05, 0.1, 0.275, 'escuro', esp=0.006)
    for x in (-0.385, 0.385):
        L.caixa((0.03, 0.02, BH - 0.05), (x, yf - 0.01, z0 + 0.05), 'parede')
    # Corpo central mais alto com o portão grande e o frontão
    CW = 0.4
    L.caixa((CW, 0.06, BH + 0.1), (0, yf - 0.02, z0), 'ocre')
    L.caixa((CW + 0.03, 0.08, 0.035), (0, yf - 0.02, z0 + BH + 0.065), 'parede')
    L.prisma([(-CW / 2 - 0.02, 0), (CW / 2 + 0.02, 0), (0, 0.16)], 0.07, (0, yf - 0.02, z0 + BH + 0.1), 'parede',
             eixo='Y')
    L.prisma([(-CW / 2 + 0.02, 0), (CW / 2 - 0.02, 0), (0, 0.12)], 0.074, (0, yf - 0.02, z0 + BH + 0.105), 'ocre',
             eixo='Y')
    arco('frente', yf - 0.05, 0, z0 + 0.05, 0.22, 0.38, 'parede', esp=0.01)
    arco('frente', yf - 0.06, 0, z0 + 0.05, 0.17, 0.35, 'escuro', esp=0.006)
    for x in (-CW / 2 + 0.018, CW / 2 - 0.018):
        L.caixa((0.044, 0.075, BH + 0.065), (x, yf - 0.02, z0), 'parede')
    # Torrinhas nos cantos da frente
    for sx in (-1, 1):
        tx, ty = sx * (xd - 0.06), yf + 0.06
        L.caixa((0.14, 0.14, BH + 0.2), (tx, ty, z0), 'parede', chanfro=0.006)
        L.caixa((0.16, 0.16, 0.03), (tx, ty, z0 + BH + 0.2), 'ocre')
        L.cilindro(0.11, 0.12, (tx, ty, z0 + BH + 0.23), 'terracota', lados=4, r_topo=0, rot=(0, 0, 45))
        L.caixa((0.05, 0.01, 0.1), (tx, ty - 0.075, z0 + BH + 0.06), 'vidro_escuro')
        if sx > 0:
            L.caixa((0.01, 0.05, 0.1), (tx + 0.075, ty, z0 + BH + 0.06), 'vidro_escuro')

    # Lado direito: arcos menores com janelas gradeadas
    for k, y in enumerate((by - 0.13, by + 0.1, by + 0.33)):
        arco('direita', xd, y, z0 + 0.12, 0.14, 0.24, 'parede', esp=0.01)
        arco('direita', xd + 0.01, y, z0 + 0.13, 0.1, 0.21, 'vidro_escuro', esp=0.006)
        L.caixa((0.008, 0.008, 0.16), (xd + 0.02, y, z0 + 0.13), 'grade')
    for y in (by - 0.245, by - 0.015, by + 0.215):
        L.caixa((0.02, 0.04, BH - 0.05), (xd + 0.01, y, z0 + 0.05), 'parede')

    # Caixotes de frutas e verduras na porta
    for (x, cor) in ((-0.1, 'laranja'), (0.1, 'verde'), (0.18, 'amarelo')):
        L.caixa((0.07, 0.06, 0.04), (x, yf - 0.16, z0), 'madeira_clara')
        L.caixa((0.06, 0.05, 0.012), (x, yf - 0.16, z0 + 0.04), cor)


L.principal(__file__, construir)
