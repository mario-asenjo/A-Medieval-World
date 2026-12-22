"""Texturas: reciben los puntos visibles de un material y ajustan el tono."""
import numpy as np
from motor import ruido
from paleta import RAMPAS


def _locales(d, ang):
    a = np.radians(ang); c, n = np.cos(a), np.sin(a)
    P, N, mod = d['P'], d['N'], d['mod']
    X = P[:, 0] - mod.cx; Y = P[:, 1] - mod.cy
    U = X * c + Y * n; V = -X * n + Y * c
    NU = N[:, 0] * c + N[:, 1] * n; NV = -N[:, 0] * n + N[:, 1] * c
    return U, V, P[:, 2], NU, NV, N[:, 2]


def piedra(ang=0, hilada=9, largo=20, musgo=0, semilla=0):
    """Sillares grandes con juntas rotas, bloques desiguales y musgo en la base."""
    def f(d, t):
        U, V, Z, NU, NV, NZ = _locales(d, ang)
        techo = NZ > 0.75
        lado = np.abs(NU) > np.abs(NV)
        a = np.where(lado, V, U)
        fila = np.floor(Z / hilada).astype(int)
        a2 = a + (fila % 2) * largo / 2 + np.floor(ruido(fila, s=semilla) * 6)
        col = np.floor(a2 / largo).astype(int)
        junta = ((Z % hilada) < 1) | ((a2 % largo) < 1.25)
        blo = ruido(fila, col, lado, s=semilla + 1)
        # losas en lo que mira arriba
        lu = np.floor(U / largo * 1.4).astype(int); lv = np.floor(V / largo * 1.4).astype(int)
        juntat = ((U / largo * 1.4) % 1 < 0.09) | ((V / largo * 1.4) % 1 < 0.09)
        blot = ruido(lu, lv, s=semilla + 2)
        junta = np.where(techo, juntat, junta); blo = np.where(techo, blot, blo)
        rota = ruido(np.floor(U), np.floor(V), Z, s=semilla + 3) < 0.25
        t = t - (junta & ~rota) + (blo > 0.9) - (blo < 0.14)
        # desgaste: picado suelto
        pic = ruido(np.floor(U), np.floor(V), Z, s=semilla + 4)
        t = t - (pic < 0.02) + ((pic > 0.985) & ~techo)
        extra = []
        if musgo:
            h = musgo * (0.35 + 0.9 * ruido(np.floor(U / 7), np.floor(V / 7), s=semilla + 5))
            mm = (Z < h) & (ruido(np.floor(U / 2), np.floor(V / 2), np.floor(Z / 2), s=semilla + 6) < 0.6)
            mm &= ~techo
            mm |= techo & (ruido(np.floor(U / 3), np.floor(V / 3), np.floor(Z / 6), s=semilla + 7) < 0.07)
            tm = np.clip(t, 0, 3)
            extra.append((mm, np.array(RAMPAS['follaje'], np.uint8)[tm][mm]))
        return t, extra
    return f


def teja(ang=0, paso=4):
    def f(d, t):
        U, V, Z, NU, NV, NZ = _locales(d, ang)
        fila = np.floor(Z / paso * 1.3).astype(int)
        linea = (Z / paso * 1.3) % 1 < 0.3
        col = np.floor((U + (fila % 2) * 2) / 4).astype(int)
        r = ruido(fila, col, NV > 0, s=9)
        return t - linea + (r > 0.85) - (r < 0.1)
    return f


def tablas(ang=0, ancho=4, vertical=True):
    def f(d, t):
        U, V, Z, NU, NV, NZ = _locales(d, ang)
        a = np.where(np.abs(NU) > np.abs(NV), V, U) if vertical else Z
        r = ruido(np.floor(a / ancho), s=4)
        return t - ((a % ancho) < 1) + (r > 0.8)
    return f


def plano(delta=0):
    return lambda d, t: t + delta


def fijo(tono):
    return lambda d, t: np.full_like(t, tono)
