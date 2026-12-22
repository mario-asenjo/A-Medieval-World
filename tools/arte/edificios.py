"""Edificios de Valdorna."""
import numpy as np
from motor import Modelo
import texturas as tx

P, HUECO, TEJA, MAD, AZA, LINO, AZUL, ROJO, CUERDA = range(1, 10)


def _mats(m, ang, musgo=26):
    m.mat(P, 'piedra', tx.piedra(ang, musgo=musgo))
    m.mat(HUECO, 'hueco', tx.fijo(0))
    m.mat(TEJA, 'teja', tx.teja(ang))
    m.mat(MAD, 'madera', tx.tablas(ang))
    m.mat(AZA, 'azafran', tx.plano(0))
    m.mat(LINO, 'lino', tx.plano(0))
    m.mat(AZUL, 'azul', tx.plano(0))
    m.mat(ROJO, 'teja', tx.plano(0))
    m.mat(CUERDA, 'madera', tx.fijo(1))


def granero():
    """Granero colosal: bloque ataluzado, contrafuertes, pocas ventanas, escalinata."""
    ang = -30
    m = Modelo(280, 270, 280, cx=140, cy=122)
    _mats(m, ang, musgo=14)
    U, V = m.ejes(ang); Z = m.Z
    HU, HV, ALTO = 92, 46, 210
    tal = 6 * np.minimum(Z, 70) / 70
    hu = HU - tal; hv = HV - tal
    hut, hvt = HU - 6, HV - 6
    # cuerpo
    m.pon((np.abs(U) < hu) & (np.abs(V) < hv) & (Z < ALTO), P)
    # contrafuertes de la fachada y del costado
    # escalonados en tres cuerpos, con remate inclinado
    def esc3(z):
        return np.where(z < 64, 15, np.where(z < 76, 15 - (z - 64) * 0.5, np.where(z < 128, 9,
               np.where(z < 138, 9 - (z - 128) * 0.5, np.where(z < 178, 4, 4 - (z - 178) * 0.5)))))
    sal = esc3(Z)
    for uc in (-75, -46, -17, 17, 46, 75):
        m.pon((np.abs(U - uc) < 5.5) & (V >= 0) & (V < hv + sal) & (Z < 186), P)
    for vc in (-22, 22):
        m.pon((np.abs(V - vc) < 5.5) & (U <= 0) & (U > -hu - sal) & (Z < 186), P)
    # canecillos y cornisa con pretil
    m.pon((np.abs(U) < hut + 3) & (np.abs(V) < hvt + 3) & (Z >= 196) & (Z < 204)
          & ((np.floor((U + V) / 5) % 2) == 0), P)
    m.pon((np.abs(U) < hut + 6) & (np.abs(V) < hvt + 6) & (Z >= 204) & (Z < 214), P)
    m.pon((np.abs(U) < hut + 6) & (np.abs(V) < hvt + 6) & ~((np.abs(U) < hut + 2) & (np.abs(V) < hvt + 2))
          & (Z >= 214) & (Z < 220), P)
    # ático y tejado a dos aguas
    au, av = hut - 9, hvt - 9
    m.pon((np.abs(U) < au) & (np.abs(V) < av) & (Z >= 214) & (Z < 240), P)
    m.pon((np.abs(U) < au) & (np.abs(V) < av) & (Z >= 240) & (Z < 240 + (av - np.abs(V)) * 0.75), P)
    m.pon((np.abs(U) < au + 4) & (np.abs(V) < av + 4) & (Z >= 238)
          & (Z < 242 + (av + 4 - np.abs(V)) * 0.75) & (Z >= 238 + (av - np.abs(V)) * 0.75), TEJA)
    # respiraderos del ático
    for uc in (-60, -40, -20, 0, 20, 40, 60):
        k = (np.abs(U - uc) < 2.5) & (Z >= 224) & (Z < 233)
        m.quita(k & (V > av - 3)); m.pon(k & (V > av - 5) & (V <= av - 3), HUECO)
    # saeteras
    for uc in (-60.5, -31.5, 31.5, 60.5):
        k = (np.abs(U - uc) < 2.5) & (Z >= 138) & (Z < 178)
        m.quita(k & (V > hv - 4)); m.pon(k & (V > hv - 6) & (V <= hv - 4), HUECO)
    k = (np.abs(V) < 2.5) & (Z >= 138) & (Z < 178)
    m.quita(k & (U < -hu + 4)); m.pon(k & (U < -hu + 6) & (U >= -hu + 4), HUECO)
    # portón con arco
    arco = (np.abs(U) < 10) & ((Z < 56) | (U ** 2 + (Z - 56) ** 2 < 100)) & (Z >= 20)
    m.quita(arco & (V > hv - 7) & (V < hv + 20))
    m.pon(arco & (V > hv - 9) & (V <= hv - 7), MAD)
    m.pon((np.abs(U) < 1) & (Z >= 20) & (Z < 66) & (V > hv - 9) & (V <= hv - 7), HUECO)
    # rellano y escalinata
    v0 = HV - 3
    m.pon((np.abs(U) < 11.5) & (V >= v0) & (V < v0 + 15) & (Z < 20), P)
    esc = 20 - 4 * (np.floor((V - (v0 + 15)) / 5) + 1)
    m.pon((np.abs(U) < 11.5) & (V >= v0 + 15) & (V < v0 + 40) & (Z < esc), P)
    # pescante con saco
    m.pon((np.abs(U) < 1.6) & (V > hvt - 2) & (V < hvt + 17) & (Z >= 186) & (Z < 190), MAD)
    m.pon((np.abs(U) < 0.8) & (np.abs(V - (hvt + 14)) < 0.8) & (Z >= 150) & (Z < 186), CUERDA)
    m.pon((U ** 2 + (V - (hvt + 14)) ** 2 + ((Z - 144) * 0.75) ** 2 < 30), LINO)
    # estandartes de azafrán bajo las saeteras
    for uc in (-31.5, 31.5):
        cola = np.abs(U - uc) * 1.2
        m.pon((np.abs(U - uc) < 5.5) & (V >= hv) & (V < hv + 1.8) & (Z < 132) & (Z > 78 + 6 - cola), AZA)
        m.pon((np.abs(U - uc) < 7) & (V >= hv) & (V < hv + 2.6) & (Z >= 131) & (Z < 134), MAD)
    # ropa tendida entre dos contrafuertes
    vt = HV + 9
    m.pon((U > -75) & (U < -46) & (np.abs(V - vt) < 0.8) & (np.abs(Z - 40) < 0.8), CUERDA)
    for uc, an, la, mt in ((-70, 3.5, 11, LINO), (-63, 2.5, 8, AZUL), (-56, 3.5, 12, ROJO), (-50, 2.5, 9, LINO)):
        m.pon((np.abs(U - uc) < an) & (np.abs(V - vt) < 1.2) & (Z <= 40) & (Z > 40 - la), mt)
    return m


def casa():
    """Casa de aldea: zócalo de piedra, entramado y tejado de teja."""
    ang = -30
    m = Modelo(120, 120, 110, cx=60, cy=56)
    _mats(m, ang, musgo=8)
    U, V = m.ejes(ang); Z = m.Z
    hu, hv = 34, 24
    m.pon((np.abs(U) < hu) & (np.abs(V) < hv) & (Z < 14), P)
    m.pon((np.abs(U) < hu - 1) & (np.abs(V) < hv - 1) & (Z >= 14) & (Z < 46), LINO)
    # entramado de madera
    ent = (np.abs(U) > hu - 4) & (np.abs(V) > hv - 4) & (np.abs(U) < hu) & (np.abs(V) < hv)
    m.pon(ent & (Z >= 14) & (Z < 46), MAD)
    m.pon((np.abs(U) < hu) & (np.abs(V) < hv) & (((Z >= 14) & (Z < 17)) | ((Z >= 43) & (Z < 46)))
          & ~((np.abs(U) < hu - 1) & (np.abs(V) < hv - 1)), MAD)
    for uc in (-12, 12):
        m.pon((np.abs(U - uc) < 1.5) & (V >= hv - 2) & (V < hv) & (Z >= 14) & (Z < 46), MAD)
    # hastiales y tejado
    m.pon((np.abs(U) < hu - 1) & (np.abs(V) < hv - 1) & (Z >= 46) & (Z < 46 + (hv - np.abs(V)) * 1.05), LINO)
    m.pon((np.abs(U) < hu + 4) & (np.abs(V) < hv + 5) & (Z >= 42 + (hv - np.abs(V)) * 1.05 - 1)
          & (Z < 47 + (hv + 5 - np.abs(V)) * 1.05) & (Z >= 41), TEJA)
    # puerta y ventana
    pu = (np.abs(U + 0) < 5) & (Z < 30) & (Z >= 3)
    m.pon(pu & (V >= hv - 2) & (V < hv), MAD); m.pon(pu & (V >= hv - 1.5) & (V < hv) & (np.abs(U) < 0.7), HUECO)
    for uc in (-23, 22):
        m.pon((np.abs(U - uc) < 4) & (Z >= 24) & (Z < 36) & (V >= hv - 2) & (V < hv), HUECO)
    m.pon((np.abs(V) < 4) & (Z >= 24) & (Z < 36) & (U <= -hu + 2) & (U > -hu), HUECO)
    # chimenea
    m.pon((np.abs(U - 18) < 4.5) & (np.abs(V + 8) < 4.5) & (Z >= 46) & (Z < 86), P)
    return m
