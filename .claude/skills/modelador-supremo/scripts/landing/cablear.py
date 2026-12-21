# -*- coding: utf-8 -*-
"""Cambia cada src="PENDING::<slot>" por la URL real del CDN de Shopify (cdn_map.json), con
el ancho de render por formato (&width=): el CDN sirve una versión redimensionada y en WebP.

IDEMPOTENTE: lee los bloques fuente de _landing/blocks/ (conservan los PENDING::) y escribe
las copias cableadas en _landing/cableado/. ensamblar.py toma de ahí.

NO TOLERA FALTANTES: un PENDING:: que llega a Shopify es una imagen rota en producción.

También reemplaza el marcador [[URL_CHECKOUT]] de los CTA de compra por --checkout <URL>.
Sin --checkout el marcador queda, y ensamblar.py se niega a escribir la plantilla.

Uso: python cablear.py "<carpeta _landing>" [--mapa cdn_map.json] [--checkout https://pay.../xyz]
"""
import io, json, os, re, sys

land = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
mapa_p = sys.argv[sys.argv.index("--mapa") + 1] if "--mapa" in sys.argv else os.path.join(land, "cdn_map.json")
checkout = sys.argv[sys.argv.index("--checkout") + 1] if "--checkout" in sys.argv else None
SRC = os.path.join(land, "blocks")
OUT = os.path.join(land, "cableado")
ANCHOS = [("_169", 1400), ("_11", 700), ("_45", 480), ("_916", 440)]

if not os.path.exists(mapa_p):
    sys.exit("falta %s — correr scripts/shopify/subir_imagenes.py primero" % mapa_p)
CDN = json.load(io.open(mapa_p, encoding="utf-8"))
os.makedirs(OUT, exist_ok=True)


def con_ancho(url, slot):
    for suf, w in ANCHOS:
        if slot.endswith(suf):
            return "%s%swidth=%d" % (url, "&" if "?" in url else "?", w)
    return url


faltan, total = set(), 0
for fname in ["css.liquid", "bloque-1.liquid", "bloque-2.liquid"]:
    s = io.open(os.path.join(SRC, fname), encoding="utf-8").read()
    slots = re.findall(r"PENDING::([A-Za-z0-9_]+)", s)
    total += len(slots)
    for slot in set(slots):
        if slot in CDN and CDN[slot].get("url"):
            s = s.replace("PENDING::" + slot, con_ancho(CDN[slot]["url"], slot))
        else:
            faltan.add(slot)
    if checkout:
        s = s.replace("[[URL_CHECKOUT]]", checkout)
    elif "[[URL_CHECKOUT]]" in s:
        print("  !! %s: quedan CTA con [[URL_CHECKOUT]] — pasá --checkout <URL> (o avisá PENDIENTE)" % fname)
    dst = os.path.join(OUT, fname)
    io.open(dst + ".tmp", "w", encoding="utf-8", newline="\n").write(s)
    os.replace(dst + ".tmp", dst)
    print("cableado:", fname, len(slots), "referencias")

if faltan:
    for f in sorted(faltan):
        print("  !! sin URL en el mapa:", f)
    sys.exit("faltan %d slots — no ensamblar la plantilla así" % len(faltan))
print("OK — %d referencias cableadas, cero PENDING. Ensamblar con --blocks \"%s\"" % (total, OUT))
