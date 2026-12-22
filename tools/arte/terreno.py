"""Terreno: celdas hexagonales de 64 x 48 px con faldón de 16 px por nivel.
Las texturas son periódicas en la retícula, así que no se ve la junta entre celdas."""
import numpy as np
from scipy import ndimage as ndi
from paleta import RAMPAS

TW, TH, FILA, ESC = 64, 48, 36, 16
VECINOS = [(64, 0), (32, 36), (-32, 36), (-64, 0), (-32, -36), (32, -36)]   # E, SE, SO, O, NO, NE

_yy, _xx = np.mgrid[0:TH, 0:TW]
HEX = np.abs(_xx + 0.5 - 32) * 12 / 32 + np.abs(_yy + 0.5 - 24) <= 24


PH, PW = 288, 256      # la textura se repite cada 4 celdas de ancho y 8 filas


def _campo(rng, sigma):
    return ndi.gaussian_filter(rng.random((PH, PW)), sigma, mode='wrap')


def _sello(t, y, x, puntos, v):
    for dy, dx in puntos:
        t[(y + dy) % PH, (x + dx) % PW] = v


def _hierba():
    rng = np.random.default_rng(7)
    t = np.full((PH, PW), 2, np.int8)
    c = _campo(rng, 9.0)
    t[c > np.quantile(c, 0.84)] = 3
    for _ in range(420):          # matas oscuras
        y, x = rng.integers(0, PH), rng.integers(0, PW)
        _sello(t, y, x, [(0, 0), (-1, 0), (0, 2), (-1, 3)][:rng.integers(2, 5)], 1)
    for _ in range(260):          # briznas claras
        y, x = rng.integers(0, PH), rng.integers(0, PW)
        _sello(t, y, x, [(0, 0), (-1, 1)][:rng.integers(1, 3)], 4)
    return t, c


def _tierra():
    rng = np.random.default_rng(8)
    t = np.full((PH, PW), 3, np.int8)
    c = _campo(rng, 3.0)
    t[c > np.quantile(c, 0.8)] = 4
    for _ in range(350):
        y, x = rng.integers(0, PH), rng.integers(0, PW)
        _sello(t, y, x, [(0, 0), (0, 1)][:rng.integers(1, 3)], 2)
    return t


def _agua(fase=0):
    rng = np.random.default_rng(9)
    t = np.full((PH, PW), 2, np.int8)
    c = _campo(rng, 11.0)
    t[c < np.quantile(c, 0.16)] = 1
    for _ in range(190):          # ondas
        y, x = rng.integers(0, PH), rng.integers(0, PW)
        n = rng.integers(3, 8)
        _sello(t, y, (x + fase * 2) % PW, [(0, i) for i in range(n)], 3)
        if rng.random() < 0.3:
            _sello(t, y, (x + fase * 2) % PW, [(0, 1)], 4)
    return t


T_HIERBA, C_HIERBA = _hierba()
T_TIERRA = _tierra()
C_FINO = _campo(np.random.default_rng(4), 4.0)


def _col(rampa, t):
    return np.array(RAMPAS[rampa], np.uint8)[np.clip(t, 0, len(RAMPAS[rampa]) - 1)]


def _recorte(tex, cx, cy):
    """Trozo de textura periódica bajo la celda centrada en (cx, cy)."""
    return tex[(_yy + cy - 24) % PH, (_xx + cx - 32) % PW]


def celda(tipo='hierba', cx=32, cy=24, camino=(), variante=0, fase=0, faldon='tierra'):
    """Devuelve una imagen RGBA de 64 x 64: hexágono arriba y faldón debajo."""
    img = np.zeros((TH + ESC, TW, 4), np.uint8)
    rng = np.random.default_rng(variante * 131 + 5)
    if tipo == 'agua':
        top = _col('agua', _recorte(_agua(fase), cx, cy))
    else:
        top = _col('hierba', _recorte(T_HIERBA, cx, cy))
        if camino:
            # distancia (en suelo sin achatar) a los tramos centro -> vecino
            px = _xx + 0.5 - 32; py = (_yy + 0.5 - 24) / 0.6495
            d = np.full(px.shape, 1e9)
            for k in camino:
                vx, vy = VECINOS[k][0], VECINOS[k][1] / 0.6495
                tt = np.clip((px * vx + py * vy) / (vx * vx + vy * vy), 0, 1)
                d = np.minimum(d, np.hypot(px - tt * vx, py - tt * vy))
            if len(camino) == 1:
                d = np.minimum(d, np.hypot(px, py) - 3)
            ancho = 12.5 + 60 * (_recorte(C_FINO, cx, cy) - 0.5)
            dentro = d < ancho; orilla = (d >= ancho) & (d < ancho + 1.6)
            top[dentro] = _col('tierra', _recorte(T_TIERRA, cx, cy))[dentro]
            top[orilla] = RAMPAS['hierba'][1]
        if variante and not camino:      # flores y piedras, lejos del borde
            for _ in range(variante + 1):
                y, x = rng.integers(14, 34), rng.integers(14, 50)
                if rng.random() < 0.7:
                    c = RAMPAS['lino'][2] if rng.random() < 0.5 else RAMPAS['azafran'][2]
                    top[y, x] = c; top[y + 1, x] = RAMPAS['hierba'][0]
                else:
                    top[y, x:x + 3] = RAMPAS['piedra'][3]; top[y + 1, x:x + 3] = RAMPAS['piedra'][1]
    # faldón: el borde inferior del hexágono, extruido
    yy, xx = np.mgrid[0:TH + ESC, 0:TW]
    bajo = np.zeros((TH + ESC, TW), bool)
    for k in range(1, ESC + 1):
        bajo[k:k + TH] |= HEX
    bajo[:TH] &= ~HEX
    prof = yy - (24 + 24 - np.abs(xx + 0.5 - 32) * 12 / 32)      # px por debajo del borde
    r = np.random.default_rng(3).random((TH + ESC, TW))
    if faldon == 'roca':
        g = ndi.gaussian_filter(np.random.default_rng(5).random((TH + ESC, TW)), (2.5, 1.0))
        grieta = np.abs(g - 0.5) < 0.012
        t = np.where(xx < 32, 3, 2) - grieta - (g < 0.44) + (g > 0.57) + (r > 0.95)
        t = np.where(prof < 1.5, 4, t)
        f = _col('piedra', t.astype(int))
    else:
        t = np.where(xx < 32, 2, 1) - (r < 0.1) + (r > 0.92) - ((yy % 5 == 0) & (r < 0.6))
        f = _col('tierra', t.astype(int))
        f[prof < 2.5] = RAMPAS['hierba'][1]
        f[(prof < 4) & (r > 0.6)] = RAMPAS['hierba'][0]
    img[:TH][HEX, :3] = top[HEX]; img[:TH][HEX, 3] = 255
    img[bajo, :3] = f[bajo]; img[bajo, 3] = 255
    return img
