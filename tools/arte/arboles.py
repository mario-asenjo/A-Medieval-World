"""Árboles de Valdorna."""
import numpy as np
from motor import Modelo, ruido
import texturas as tx

TRONCO, HOJA = 1, 2


def _hojas(d, t):
    P = d['P']
    r = ruido(np.floor(P[:, 0] / 3), np.floor(P[:, 1] / 3), np.floor(P[:, 2] / 3), s=11)
    N = d['N']
    bajo = (N[:, 2] < 0.15).astype(int) + ((N[:, 2] < -0.25) | (d['ao'] > 0.35)).astype(int)
    luz = (d['nl'] > 0.86) & (r > 0.45)
    return np.minimum(t, 3) - bajo + luz + (r > 0.9) - (r < 0.2)


def roble(semilla=0):
    rng = np.random.default_rng(semilla)
    m = Modelo(84, 84, 100, cx=42, cy=42)
    m.mat(TRONCO, 'madera', lambda d, t: t - 1 - (ruido(d['P'][:, 0], np.floor(d['P'][:, 2] / 5), s=3) < 0.3))
    m.mat(HOJA, 'follaje', _hojas)
    X, Y, Z = m.X, m.Y, m.Z
    rad = np.where(Z < 8, 8.5 - Z * 0.45, 5.0 - Z * 0.02)
    m.pon((X ** 2 + Y ** 2 < rad ** 2) & (Z < 46), TRONCO)
    for a, r, z in ((0.6, 11, 44), (2.6, 12, 42), (4.4, 10, 46)):      # ramas
        t = np.clip((Z - 30) / (z - 30), 0, 1)
        m.pon(((X - np.cos(a) * r * t) ** 2 + (Y - np.sin(a) * r * t) ** 2 < 2.4 ** 2) & (Z >= 30) & (Z < z), TRONCO)
    # copa: racimos sobre un elipsoide
    n = 34
    for i in range(n):
        th = rng.uniform(0, 2 * np.pi); ph = np.arccos(rng.uniform(-0.55, 1))
        R = rng.uniform(0.75, 1.0)
        cx = 23 * R * np.sin(ph) * np.cos(th); cy = 23 * R * np.sin(ph) * np.sin(th); cz = 56 + 20 * R * np.cos(ph)
        r = rng.uniform(6.5, 10.5)
        m.pon((X - cx) ** 2 + (Y - cy) ** 2 + (Z - cz) ** 2 < r * r, HOJA)
    m.pon(X ** 2 + Y ** 2 + ((Z - 56) / 0.8) ** 2 < 20 ** 2, HOJA)
    return m
