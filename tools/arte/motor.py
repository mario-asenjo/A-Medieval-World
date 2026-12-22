"""Motor de dibujo: modelos de vóxeles proyectados con la cámara del juego.

Un vóxel mide 1 px de ancho. La cámara es ortográfica y mira de frente,
inclinada 40,5 grados: da el hexágono de 64 x 48 px del GDD.
Ejes: x a la derecha, y hacia el espectador, z hacia arriba.
"""
import numpy as np
from scipy import ndimage as ndi
from PIL import Image
from paleta import RAMPAS, CONTORNO

KY = 48 / (64 * 2 / np.sqrt(3))      # px de pantalla por vóxel de fondo (0,65)
KZ = float(np.sqrt(1 - KY ** 2))     # px de pantalla por vóxel de altura (0,76)
LUZ = np.array([-0.38, 0.52, 0.76]); LUZ = LUZ / np.linalg.norm(LUZ)


def ruido(*c, s=0):
    """Ruido determinista en [0,1) a partir de coordenadas enteras."""
    h = np.zeros(np.broadcast(*c).shape, np.uint32) + np.uint32(s * 374761393 + 17)
    for i, a in enumerate(c):
        h = (h ^ (np.asarray(a).astype(np.int64).astype(np.uint32) * np.uint32([73856093, 19349663, 83492791, 2654435761][i % 4]))) * np.uint32(2246822519)
        h ^= h >> np.uint32(13)
    h = h * np.uint32(3266489917); h ^= h >> np.uint32(16)
    return (h & np.uint32(0xFFFFFF)) / float(0x1000000)


class Modelo:
    def __init__(s, nx, ny, nz, cx=None, cy=None):
        s.m = np.zeros((nx, ny, nz), np.uint8)
        s.cx = nx // 2 if cx is None else cx
        s.cy = ny // 2 if cy is None else cy
        s.X, s.Y, s.Z = np.ogrid[:nx, :ny, :nz]
        s.X = s.X - s.cx; s.Y = s.Y - s.cy
        s.mats = {}          # id -> (rampa, textura)

    def mat(s, i, rampa, tex=None):
        s.mats[i] = (rampa, tex)

    def ejes(s, grados):
        a = np.radians(grados); c, n = np.cos(a), np.sin(a)
        return s.X * c + s.Y * n, -s.X * n + s.Y * c

    def pon(s, masc, i):
        s.m[np.broadcast_to(masc, s.m.shape)] = i

    def quita(s, masc):
        s.m[np.broadcast_to(masc, s.m.shape)] = 0


def _muestra(vol, p):
    q = np.rint(p).astype(np.int32)
    ok = np.ones(len(q), bool)
    for k in range(3):
        ok &= (q[:, k] >= 0) & (q[:, k] < vol.shape[k])
    r = np.zeros(len(q), vol.dtype)
    r[ok] = vol[q[ok, 0], q[ok, 1], q[ok, 2]]
    return r


def _en_sombra(occ, p, pasos, paso=1.0):
    som = np.zeros(len(p), bool)
    viv = np.arange(len(p))
    q = p.astype(np.float32).copy()
    top = np.array(occ.shape) + 2
    for _ in range(pasos):
        q += (LUZ * paso).astype(np.float32)
        d = _muestra(occ, q[viv])
        som[viv[d]] = True
        fuera = (q[viv, 2] > top[2]) | (q[viv, 1] > top[1]) | (q[viv, 0] < -2)
        viv = viv[~d & ~fuera]
        if len(viv) == 0:
            break
    return som


def dibuja(mod, margen=0, sombra_suelo=True, contorno=False, suave=1.0, ao=True):
    """Devuelve (imagen RGBA, mascara de sombra en el suelo, ancla x, ancla y)."""
    m = mod.m; nx, ny, nz = m.shape
    occ = m > 0
    arr = np.zeros_like(occ); arr[:, :, :-1] = occ[:, :, 1:]
    fre = np.zeros_like(occ); fre[:, :-1, :] = occ[:, 1:, :]
    x, y, z = np.nonzero(occ & ~(arr & fre))
    W = nx + 2 * margen
    oy = int(np.ceil(nz * KZ)) + margen
    H = oy + int(np.ceil(ny * KY)) + margen
    sup = y * KY - (z + 1) * KZ; inf = (y + 1) * KY - z * KZ
    ra = np.ceil(sup - 0.5).astype(np.int32); rb = np.floor(inf - 0.5).astype(np.int32)
    prof = (y + 0.5) * KZ + (z + 0.5) * KY
    n = len(x); idx = np.arange(n)
    dos = rb > ra
    filas = np.concatenate([ra, rb[dos]]); cols = np.concatenate([x, x[dos]])
    ids = np.concatenate([idx, idx[dos]]); pr = np.concatenate([prof, prof[dos]])
    o = np.argsort(pr, kind='stable')
    buf = np.full((H, W), -1, np.int64)
    buf[filas[o] + oy, cols[o] + margen] = ids[o]
    vis = buf >= 0
    v = buf[vis]
    P = np.stack([x[v], y[v], z[v]], 1).astype(np.float32)
    mat = m[x[v], y[v], z[v]]

    g = ndi.gaussian_filter(occ.astype(np.float32), suave)
    gp = np.pad(g, 1)
    xi, yi, zi = x[v] + 1, y[v] + 1, z[v] + 1
    N = -np.stack([gp[xi + 1, yi, zi] - gp[xi - 1, yi, zi],
                   gp[xi, yi + 1, zi] - gp[xi, yi - 1, zi],
                   gp[xi, yi, zi + 1] - gp[xi, yi, zi - 1]], 1)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-6)
    del gp

    som = _en_sombra(occ, P + N * 1.6, int(1.3 * max(nx, ny, nz)))
    if ao:
        g2 = ndi.gaussian_filter(occ.astype(np.float32), 3.0)
        oc = _muestra(g2, P + N * 3.0)
        oc = np.clip((oc - 0.22) / 0.35, 0, 1)
    else:
        oc = np.zeros(len(P), np.float32)

    nl = np.clip(N @ LUZ, 0, 1) * ~som
    tono = np.where(nl < 0.12, 1, np.where(nl < 0.45, 2, np.where(nl < 0.68, 3, 4))).astype(np.int32)
    tono += ((nl < 0.12) & (N[:, 2] > 0.75))           # luz de cielo sobre lo que mira arriba
    tono -= (oc > 0.55)

    rgb = np.zeros((len(P), 3), np.uint8)
    d = dict(P=P, N=N, nl=nl, som=som, ao=oc, mod=mod)
    for i, (rampa, tex) in mod.mats.items():
        k = mat == i
        if not k.any():
            continue
        ramp = RAMPAS[rampa] if isinstance(rampa, str) else rampa
        t = tono[k].copy()
        if len(ramp) < 5:
            t = (t * (len(ramp) - 1) + 2) // 4
        nombre = None
        if tex is not None:
            r = tex({kk: (vv[k] if isinstance(vv, np.ndarray) else vv) for kk, vv in d.items()}, t)
            if isinstance(r, tuple):
                t, nombre = r
            else:
                t = r
        t = np.clip(t, 0, len(ramp) - 1)
        rgb[k] = np.array(ramp, np.uint8)[t]
        if nombre is not None:          # (mascara, color) pintado encima
            for mk, col in nombre:
                sub = np.nonzero(k)[0][mk]
                rgb[sub] = col
    img = np.zeros((H, W, 4), np.uint8)
    img[vis, :3] = rgb; img[vis, 3] = 255

    if contorno:
        a = img[:, :, 3] > 0
        fuera = np.zeros_like(a)
        fuera[1:, :] |= ~a[:-1, :]; fuera[:-1, :] |= ~a[1:, :]
        fuera[:, 1:] |= ~a[:, :-1]; fuera[:, :-1] |= ~a[:, 1:]
        fuera[0, :] = fuera[-1, :] = True; fuera[:, 0] = fuera[:, -1] = True
        borde = ~a & ndi.binary_dilation(a, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
        img[borde, :3] = CONTORNO; img[borde, 3] = 255

    sm = None
    if sombra_suelo:
        ext = margen
        gx, gy = np.meshgrid(np.arange(-ext, nx + ext), np.arange(-int(ext / KY), ny + int(ext / KY)), indexing='ij')
        G = np.stack([gx.ravel(), gy.ravel(), np.zeros(gx.size)], 1).astype(np.float32)
        s = _en_sombra(occ, G, int(1.3 * max(nx, ny, nz)))
        sm = np.zeros((H, W), bool)
        r = np.rint(G[s, 1] * KY).astype(int) + oy; c = G[s, 0].astype(int) + margen
        ok = (r >= 0) & (r < H) & (c >= 0) & (c < W)
        sm[r[ok], c[ok]] = True
        sm = ndi.binary_closing(sm, np.ones((2, 1), bool))
    ax = mod.cx + margen; ay = int(round(mod.cy * KY)) + oy
    return img, sm, ax, ay


def guarda(img, ruta, escala=1):
    im = Image.fromarray(img)
    if escala != 1:
        im = im.resize((im.width * escala, im.height * escala), Image.NEAREST)
    im.save(ruta)
