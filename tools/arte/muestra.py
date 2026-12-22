"""Genera las láminas de la muestra de estilo."""
import sys, os
import numpy as np
from PIL import Image
from motor import dibuja, guarda
from paleta import RAMPAS, colores
import terreno as te
from edificios import granero, casa
from arboles import roble
from personaje import personaje, andar
from escena import escena, pega

D = sys.argv[1]; os.makedirs(D, exist_ok=True)
VERDE = RAMPAS['hierba'][2] + (255,)
KW = dict(margen=2, contorno=True, suave=0.8, ao=False, sombra_suelo=False)

def pj(*a, **k):
    k2 = dict(KW); 
    return dibuja(personaje(*a, **k), **k2)[0]

def fondo(h, w, c=VERDE):
    L = np.zeros((h, w, 4), np.uint8); L[:] = c; return L

guarda(escena(), f'{D}/escena.png', 2)

# lámina del personaje: 8 direcciones, andar en 3 direcciones y variantes
uno = pj(90); h, w = uno.shape[:2]
L = fondo(h * 5 + 10, w * 8 + 10)
for i, r in enumerate((90, 45, 0, -45, -90, -135, 180, 135)):
    pega(L, pj(r), 5 + i * w, 5)
for j, r in enumerate((90, 0, -90)):
    for i in range(6):
        pega(L, pj(r, **andar(i)), 5 + i * w, 5 + (j + 1) * h)
vars_ = [dict(sombrero=True, aspecto=dict(tunica='teja', pelo='hueco')), dict(aspecto=dict(tunica='lino', pelo='azafran', calzon='azul')),
         dict(aspecto=dict(tunica='azafran', pelo='hueco')), dict(aspecto=dict(tunica='follaje', pelo='tierra')),
         dict(aspecto=dict(tunica='piedra', pelo='lino', piel=RAMPAS['piel'][:3] + [RAMPAS['piel'][2]])), dict(sombrero=True, aspecto=dict(tunica='tierra', calzon='azul')),
         dict(aspecto=dict(tunica='teja', pelo='teja', calzon='piedra')), dict(aspecto=dict(tunica='azul', pelo='hueco', piel=RAMPAS['madera'][1:]))]
for i, v in enumerate(vars_):
    pega(L, pj(45 if i % 2 else 90, **v), 5 + i * w, 5 + 4 * h)
for i in range(2):
    pega(L, pj(45, **andar(1 + 3 * i)), 5 + (6 + i) * w, 5 + h)
guarda(L, f'{D}/personaje.png', 4)

# animación de andar
fr = []
for i in range(6):
    F = fondo(h + 4, w * 4 + 8)
    for j, r in enumerate((90, 45, 0, -90)):
        pega(F, pj(r, **andar(i)), 4 + j * w, 2)
    im = Image.fromarray(F[:, :, :3]).resize((F.shape[1] * 5, F.shape[0] * 5), Image.NEAREST)
    fr.append(im)
fr[0].save(f'{D}/personaje-andar.gif', save_all=True, append_images=fr[1:], duration=110, loop=0)

# lámina de piezas con el personaje como escala
L = fondo(250, 600, (240, 234, 214, 255))
x = 8
for t in (te.celda(), te.celda(variante=2), te.celda(camino=(0, 3)), te.celda(camino=(1, 3, 5)), te.celda('agua'), te.celda(faldon='roca')):
    pega(L, t, x, 8); x += 68
x = 10
for mod, kw in ((roble(1), {}), (roble(3), {}), (casa(), {})):
    img = dibuja(mod, margen=2, sombra_suelo=False)[0]
    ys, xs = np.nonzero(img[:, :, 3]); img = img[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    pega(L, img, x, 240 - img.shape[0]); x += img.shape[1] + 12
p = pj(90); ys, xs = np.nonzero(p[:, :, 3]); p = p[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
pega(L, p, x, 240 - p.shape[0]); x += 40
# paleta
cs = [c for r in RAMPAS.values() for c in r]
for i, (n, r) in enumerate(RAMPAS.items()):
    for j, c in enumerate(r):
        L[90 + i * 12:90 + i * 12 + 10, 470 + j * 12:470 + j * 12 + 10] = c + (255,)
guarda(L, f'{D}/piezas.png', 3)
img = dibuja(granero(), margen=2, sombra_suelo=False)[0]
B = fondo(img.shape[0] + 16, img.shape[1] + 70, (240, 234, 214, 255)); pega(B, img, 8, 8)
pega(B, p, img.shape[1] + 20, B.shape[0] - 60 - p.shape[0] + 40)
guarda(B, f'{D}/granero.png', 3)
print(len(colores()), 'colores')
