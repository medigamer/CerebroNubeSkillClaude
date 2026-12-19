# -*- coding: utf-8 -*-
"""Aplana el canal alfa y fija la medida exacta de lo que devuelve el generador.
Receta (fondo + medida) por SUFIJO del nombre del slot. Correr SIEMPRE antes de subir.

Uso:
    python normalizar.py --targets _targets.json [--fondo FBF7F0] [slot ...]
    python normalizar.py --dir <carpeta> [--fondo FBF7F0]         # todos los PNG de una carpeta
    python normalizar.py ... --web <carpeta>                      # además exporta JPEG livianos para la vía HTML

--fondo: el color base del brandbook. Un PNG con alfa aplanado contra blanco deja un borde
sucio sobre crema; se aplana contra el fondo real. Los chats (_916) siempre contra blanco.
"""
import argparse, glob, io, json, os, sys
try:
    from PIL import Image
except ImportError:
    sys.exit("Falta pillow: python -m pip install pillow")

RECETAS = {                       # sufijo: (medida, ancho web)
    "_45": ((1120, 1400), 480),   # vistazo 4:5
    "_11": ((1400, 1400), 700),   # entregables, bonos, experta 1:1
    "_169": ((1920, 1080), 1400), # hero, mecanismo, firma 16:9
    "_916": ((1080, 1920), 440),  # testimonios 9:16
    "banner_checkout": ((1738, 905), None),
}


def receta(name):
    if name.startswith("banner_checkout"):
        return RECETAS["banner_checkout"]
    for suf, val in RECETAS.items():
        if name.endswith(suf) or name == suf:
            return val
    return None


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def normalizar(name, path, fondo, web):
    r = receta(name)
    if r is None:
        print("sin receta (sufijo desconocido):", name); return
    size, ancho_web = r
    bg = (255, 255, 255) if name.endswith("_916") else fondo
    im = Image.open(path)
    alfa = 0
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        alfa = im.getchannel("A").histogram()[0]
        flat = Image.new("RGB", im.size, bg)
        flat.paste(im, mask=im.getchannel("A"))
        im = flat
    else:
        im = im.convert("RGB")
    es_banner = name.startswith("banner_checkout")
    if im.size != size and es_banner:
        # el banner NUNCA se recorta: solo se reescala, y solo si la proporción es casi la misma
        w, h = im.size
        if abs((w / h) / (size[0] / size[1]) - 1) > 0.03:
            print("RECHAZADO %s: %dx%d está lejos de 1,92:1 (deformaría el círculo). Generalo en 1792x928." % (name, w, h)); return
        im = im.resize(size, Image.LANCZOS)
    if im.size != size:
        # recorte centrado a la proporción pedida, después resize: no se deforma
        w, h = im.size
        tw, th = size
        if abs(w / h - tw / th) > 0.01:
            if w / h > tw / th:
                nw = int(h * tw / th); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
            else:
                nh = int(w * th / tw); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im = im.resize(size, Image.LANCZOS)
    tmp = path + ".tmp.png"
    im.save(tmp, "PNG", optimize=True)
    os.replace(tmp, path)
    msg = "ok %-22s %dx%d%s" % (name, size[0], size[1], (" alfa aplanado %d px" % alfa) if alfa else "")
    if web and ancho_web:
        os.makedirs(web, exist_ok=True)
        wim = im.resize((ancho_web, int(ancho_web * size[1] / size[0])), Image.LANCZOS)
        wp = os.path.join(web, name + ".jpg")
        wim.save(wp, "JPEG", quality=84, optimize=True, progressive=True)
        msg += "  web %d KB" % (os.path.getsize(wp) // 1024)
    print(msg)


ap = argparse.ArgumentParser()
ap.add_argument("--targets")
ap.add_argument("--dir")
ap.add_argument("--fondo", default="FFFFFF")
ap.add_argument("--web", default=None)
ap.add_argument("slots", nargs="*")
a = ap.parse_args()
fondo = hexrgb(a.fondo)

if a.targets:
    T = json.load(io.open(a.targets, encoding="utf-8"))
    for n in (a.slots or sorted(T)):
        if os.path.exists(T[n]):
            normalizar(n, T[n], fondo, a.web)
        else:
            print("falta", n)
elif a.dir:
    for p in sorted(glob.glob(os.path.join(a.dir, "*.png"))):
        normalizar(os.path.splitext(os.path.basename(p))[0], p, fondo, a.web)
else:
    sys.exit(__doc__)
