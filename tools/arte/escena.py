"""Escena de muestra: junta terreno, edificios, árboles y personajes."""
import sys
import numpy as np
from PIL import Image
from motor import dibuja, guarda
from paleta import RAMPAS
import terreno as te
from edificios import granero, casa
from arboles import roble
from personaje import personaje, andar

W, H = 832, 580
OSC = {}
for r in RAMPAS.values():
    for i, c in enumerate(r):
        OSC[c] = r[max(i - 1, 0)]


def centro(q, r):
    return 64 * q + 32 * (r & 1), 36 * r + 12


def celda_de(px, py):
    r = int(round((py - 12) / 36)); best = None
    for rr in (r - 1, r, r + 1):
        q = int(round((px - 32 * (rr & 1)) / 64))
        for qq in (q - 1, q, q + 1):
            cx, cy = centro(qq, rr)
            d = (px - cx) ** 2 + ((py - cy) / 0.6495) ** 2
            if best is None or d < best[0]:
                best = (d, qq, rr)
    return best[1], best[2]


def pega(lienzo, img, x, y):
    h, w = img.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, lienzo.shape[1]), min(y + h, lienzo.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    s = img[y0 - y:y1 - y, x0 - x:x1 - x]
    a = s[:, :, 3] > 0
    lienzo[y0:y1, x0:x1][a] = s[a]


def sombrea(lienzo, masc, x, y):
    h, w = masc.shape
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, lienzo.shape[1]), min(y + h, lienzo.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    m = masc[y0 - y:y1 - y, x0 - x:x1 - x]
    reg = lienzo[y0:y1, x0:x1]
    px = reg[m]
    out = px.copy()
    for c, o in OSC.items():
        k = (px[:, 0] == c[0]) & (px[:, 1] == c[1]) & (px[:, 2] == c[2])
        out[k, :3] = o
    reg[m] = out


def escena():
    nivel, agua, camino = {}, set(), set()
    for r in range(-1, 18):
        for q in range(-1, 15):
            cx, cy = centro(q, r)
            nivel[(q, r)] = 1 if (cy < 150 - max(0, cx - 200) * 0.5 and cx < 420) else 0
            if cy > 505 + 22 * np.sin(cx / 110.0):
                agua.add((q, r))
    pts = [(650, 356), (575, 440), (300, 440), (120, 400), (-40, 400)]
    ramal = [(300, 440), (262, 372)]
    union = set()
    for tr in (pts, ramal):
        ant = None
        for (ax, ay), (bx, by) in zip(tr, tr[1:]):
            for t in np.linspace(0, 1, 200):
                c = celda_de(ax + (bx - ax) * t, ay + (by - ay) * t)
                camino.add(c)
                if ant is not None and ant != c:
                    union.add((ant, c)); union.add((c, ant))
                ant = c
    L = np.zeros((H, W, 4), np.uint8); L[:, :, 3] = 255
    rng = np.random.default_rng(2)
    for r in range(-1, 18):
        for q in range(-1, 15):
            cx, cy = centro(q, r)
            if (q, r) in agua:
                img = te.celda('agua', cx, cy); dy = 6
            else:
                con = []
                if (q, r) in camino:
                    for k, (vx, vy) in enumerate(te.VECINOS):
                        if ((q, r), celda_de(cx + vx, cy + vy)) in union:
                            con.append(k)
                v = int(rng.choice([0, 0, 0, 1, 2]))
                img = te.celda('hierba', cx, cy, camino=tuple(con), variante=v,
                               faldon='roca' if nivel[(q, r)] else 'tierra')
                dy = -16 * nivel[(q, r)]
            pega(L, img, cx - 32, cy - 24 + dy)
    # objetos: (ancla x, ancla y, imagen, sombra, ax, ay)
    obj = []
    def pon(mod, x, y, alza=0, **kw):
        img, sm, ax, ay = dibuja(mod, **kw)
        obj.append((x, y, alza, img, sm, ax, ay))
    pon(granero(), 610, 300, margen=170)
    pon(casa(), 215, 345, margen=60)
    for i, (x, y, alz) in enumerate([(60, 95, 1), (150, 70, 1), (250, 100, 1), (330, 60, 1), (40, 200, 0), (120, 255, 0),
                                     (420, 215, 0), (360, 290, 0), (60, 510, 0), (460, 500, 0), (790, 470, 0), (700, 60, 0), (800, 150, 0)]):
        pon(roble(i % 5), x, y, alz, margen=48)
    kw = dict(margen=6, contorno=True, suave=0.8, ao=False)
    pon(personaje(180, **andar(1)), 430, 440, **kw)
    pon(personaje(90, sombrero=True, aspecto=dict(tunica='teja', pelo='hueco')), 285, 392, **kw)
    pon(personaje(45, aspecto=dict(tunica='lino', pelo='azafran', calzon='azul'), **andar(4)), 640, 392, **kw)
    pon(personaje(-45, aspecto=dict(tunica='azafran', pelo='hueco'), **andar(2)), 150, 425, **kw)
    pon(personaje(135, aspecto=dict(tunica='follaje', pelo='tierra')), 560, 478, **kw)
    for x, y, alza, img, sm, ax, ay in obj:
        if sm is not None:
            sombrea(L, sm, x - ax, y - ay - 16 * alza)
    for x, y, alza, img, sm, ax, ay in sorted(obj, key=lambda o: o[1]):
        pega(L, img, x - ax, y - ay - 16 * alza)
    return L


if __name__ == '__main__':
    L = escena()
    guarda(L, sys.argv[1] if len(sys.argv) > 1 else '/tmp/escena.png', 2)
