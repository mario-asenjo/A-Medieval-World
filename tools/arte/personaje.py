"""Personaje articulado: se posa con ángulos y se dibuja en 8 direcciones."""
import numpy as np
from motor import Modelo
import texturas as tx

PIEL, PELO, TUNICA, CALZON, BOTA, CINTO, OJO, EXTRA = range(1, 9)

ASPECTO = dict(piel='piel', pelo='madera', tunica='azul', calzon='tierra', bota='madera', cinto='azafran')


def _cap(m, A, B, r):
    A = np.asarray(A, float); B = np.asarray(B, float)
    d = B - A; L2 = max(float(d @ d), 1e-6)
    t = np.clip(((m.X - A[0]) * d[0] + (m.Y - A[1]) * d[1] + (m.Z - A[2]) * d[2]) / L2, 0, 1)
    return (m.X - A[0] - t * d[0]) ** 2 + (m.Y - A[1] - t * d[1]) ** 2 + (m.Z - A[2] - t * d[2]) ** 2 < r * r


def personaje(rumbo=90, pierna=(0, 0), brazo=(0, 0), bote=0, codo=(0, 0), aspecto=None, sombrero=False):
    """rumbo en grados (90 = hacia el espectador). pierna y brazo: ángulo hacia delante de
    (izquierda, derecha). codo: cuánto se levanta el antebrazo."""
    asp = dict(ASPECTO); asp.update(aspecto or {})
    m = Modelo(44, 44, 52, cx=22, cy=22)
    m.mat(PIEL, asp['piel']); m.mat(PELO, asp['pelo'], tx.plano(-1)); m.mat(TUNICA, asp['tunica'])
    m.mat(CALZON, asp['calzon'], tx.plano(-1)); m.mat(BOTA, asp['bota'], tx.plano(-1))
    m.mat(CINTO, asp['cinto']); m.mat(OJO, 'hueco', tx.fijo(0)); m.mat(EXTRA, 'tierra', tx.plano(1))
    h = np.radians(rumbo)
    F = np.array([np.cos(h), np.sin(h), 0.0]); R = np.array([-np.sin(h), np.cos(h), 0.0]); Zv = np.array([0, 0, 1.0])
    def p(lat, ade, alt):
        return R * lat + F * ade + Zv * (alt + bote)
    # piernas y botas
    for lado, ang in ((-1, pierna[0]), (1, pierna[1])):
        a = np.radians(ang)
        cad = p(lado * 2.8, 0, 13)
        pie = cad + F * np.sin(a) * 12 - Zv * (np.cos(a) * 12 + bote) + Zv * max(0.0, np.sin(a)) * 1.5
        pie[2] = max(pie[2], 1.5)
        rod = cad + (pie - cad) * 0.55
        m.pon(_cap(m, cad, rod, 2.7), CALZON)
        m.pon(_cap(m, rod, pie, 2.6), BOTA)
        m.pon(_cap(m, pie, pie + F * 1.6, 2.6), BOTA)
    # torso y cinto
    c = p(0, 0, 20)
    lat = (m.X - c[0]) * R[0] + (m.Y - c[1]) * R[1]; ade = (m.X - c[0]) * F[0] + (m.Y - c[1]) * F[1]
    torso = (lat / 6.0) ** 2 + (ade / 4.3) ** 2 + ((m.Z - c[2]) / 8.5) ** 2 < 1
    m.pon(torso & (m.Z >= 12 + bote), TUNICA)
    m.pon(torso & (m.Z >= 14.0 + bote) & (m.Z < 16.5 + bote), CINTO)
    # brazos y manos
    for i, lado in enumerate((-1, 1)):
        a = np.radians(brazo[i]); e = np.radians(codo[i])
        hom = p(lado * 6.6, 0, 25)
        cod = hom + F * np.sin(a) * 5.5 - Zv * np.cos(a) * 5.5 + R * lado * 0.6
        man = cod + F * np.sin(a + e) * 5 - Zv * np.cos(a + e) * 5
        m.pon(_cap(m, hom, cod, 2.2), TUNICA)
        m.pon(_cap(m, cod, man, 2.0), TUNICA)
        m.pon(_cap(m, man, man, 2.3), PIEL)
    # cabeza grande, sin rasgos finos: pelo y dos puntos por ojos
    cc = p(0, 0.5, 34.5)
    dx, dy, dz = m.X - cc[0], m.Y - cc[1], m.Z - cc[2]
    cab = dx * dx + dy * dy + (dz / 0.95) ** 2 < 7.6 ** 2
    m.pon(cab, PIEL)
    fa = dx * F[0] + dy * F[1]; la = dx * R[0] + dy * R[1]
    pelo = (dx * dx + dy * dy + (dz / 0.95) ** 2 < 8.3 ** 2) & ((dz * 0.9 - fa * 0.75 > 1.2) | (fa < -3.5)) & (dz > -5.5)
    m.pon(pelo, PELO)
    m.pon(cab & (fa > 5.2) & (np.abs(np.abs(la) - 2.8) < 1.0) & (np.abs(dz + 0.6) < 1.3), OJO)
    if sombrero:
        ala = (dx * dx + dy * dy < 9.4 ** 2) & (np.abs(dz - 6.6 + (dx * dx + dy * dy) * 0.012) < 1.0)
        copa = (dx * dx + dy * dy < 6.0 ** 2) & (dz >= 5.5) & (dz < 10)
        m.pon(ala | copa, EXTRA)
    return m


def andar(i, n=6):
    f = 2 * np.pi * i / n
    s = np.sin(f)
    return dict(pierna=(32 * s, -32 * s), brazo=(-24 * s, 24 * s), bote=1.0 * abs(np.cos(f)) - 0.5)
