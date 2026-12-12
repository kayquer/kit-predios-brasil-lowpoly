"""Cinema de rua art déco: fachada verde-água escalonada mais alta que a sala, frisos brancos, aleta vertical vermelha
com lâmpadas (sem letras), marquise com faixa de luzes, cartazes de cor, bilheteria no meio e sala comprida atrás
com telhado baixo e saída de emergência."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib as L  # noqa: E402


def construir():
    z0 = 0.015
    L.caixa((0.98, 1.18, z0), (0, 0, 0), 'piso')
    # Sala de projeção comprida atrás
    sw, sd, sh, sy = 0.78, 0.8, 0.46, 0.18
    L.caixa((sw, sd, sh), (0, sy, z0), 'creme', chanfro=0.008)
    L.caixa((sw + 0.012, sd + 0.012, 0.05), (0, sy, z0), 'concreto_escuro')
    L.telhado(sw, sd - 0.04, 0.1, (0, sy + 0.02, z0 + sh), 'fibrocimento', beiral=0.02, eixo='Y')
    for y in (sy - 0.15, sy + 0.05, sy + 0.25):                                       # janelinhas altas
        L.caixa((0.01, 0.1, 0.04), (sw / 2 + 0.005, y, z0 + 0.36), 'vidro_escuro')
    L.placa(0.09, 0.17, (sw / 2, sy + 0.3, z0 + 0.085), 'vermelho', 'direita', espessura=0.012)  # saída
    L.caixa((0.02, 0.12, 0.012), (sw / 2 + 0.01, sy + 0.3, z0 + 0.18), 'concreto')

    # Fachada escalonada
    fy, fd = sy - sd / 2 - 0.06, 0.14
    yf = fy - fd / 2
    for (w, h) in ((0.9, 0.62), (0.58, 0.78), (0.28, 0.92)):
        L.caixa((w, fd, h), (0, fy, z0), 'verde_agua', chanfro=0.006)
        L.caixa((w + 0.012, fd + 0.012, 0.03), (0, fy, z0 + h - 0.025), 'parede')     # coroamento
    for zz in (0.42, 0.47, 0.52):                                                      # frisos horizontais
        L.caixa((0.904, 0.006, 0.012), (0, yf - 0.003, z0 + zz), 'parede')
    for sx in (-1, 1):
        for k in range(3):
            L.caixa((0.012, 0.006, 0.26), (sx * (0.36 + k * 0.025), yf - 0.003, z0 + 0.34), 'parede')
    # Aleta vertical com lâmpadas
    L.caixa((0.06, 0.16, 0.66), (0, yf - 0.05, z0 + 0.36), 'vermelho', chanfro=0.004)
    for k in range(6):
        for sx in (-1, 1):
            L.caixa((0.008, 0.02, 0.02), (sx * 0.033, yf - 0.08, z0 + 0.42 + k * 0.1), 'amarelo')
    # Marquise com faixa de luzes
    zm = z0 + 0.3
    L.caixa((0.84, 0.21, 0.05), (0, yf - 0.105, zm), 'parede')
    L.caixa((0.844, 0.214, 0.018), (0, yf - 0.105, zm + 0.016), 'amarelo')
    L.caixa((0.86, 0.22, 0.012), (0, yf - 0.11, zm + 0.05), 'concreto_escuro')
    # Térreo: portas de vidro, bilheteria e cartazes
    for x in (-0.2, 0.2):
        L.placa(0.16, 0.24, (x, yf, z0 + 0.12), 'vidro_escuro', 'frente', espessura=0.01)
    L.caixa((0.12, 0.08, 0.2), (0, yf - 0.04, z0), 'madeira_escura')                 # bilheteria
    L.caixa((0.08, 0.082, 0.07), (0, yf - 0.04, z0 + 0.11), 'vidro')
    for (x, cor) in ((-0.38, 'roxo'), (0.38, 'laranja')):
        L.placa(0.09, 0.14, (x, yf, z0 + 0.15), 'dourado', 'frente', espessura=0.012)
        L.placa(0.07, 0.11, (x, yf - 0.012, z0 + 0.15), cor, 'frente', espessura=0.006)
    # Lado direito da fachada: cartaz
    L.placa(0.08, 0.12, (0.45, fy, z0 + 0.15), 'toldo_vermelho', 'direita', espessura=0.008)


L.principal(__file__, construir)
