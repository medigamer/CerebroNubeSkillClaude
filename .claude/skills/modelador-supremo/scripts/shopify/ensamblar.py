# -*- coding: utf-8 -*-
"""Ensambla templates/product.<sufijo>.json en la carpeta del tema a partir de los tres bloques
cableados. Toma como MOLDE una plantilla que ya viva en ese tema (copia sus secciones `main` y
de recomendaciones, deshabilitadas) para no inventar settings que el tema no espera.

Uso:
  python ensamblar.py --tema "<carpeta del tema>" --sufijo <slug>-<idioma> --blocks "<_landing/blocks>" [--molde templates/product.json]

Bloques esperados en --blocks: css.liquid, bloque-1.liquid, bloque-2.liquid (ya cableados).
Se niega a escribir si queda un PENDING:: o una llave doble dentro de un bloque.
"""
import argparse, glob, io, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("--tema", required=True)
ap.add_argument("--sufijo", required=True)
ap.add_argument("--blocks", required=True)
ap.add_argument("--molde", default=None, help="plantilla del tema a usar de molde (default: templates/product.json)")
a = ap.parse_args()


def load_json(path):
    s = io.open(path, encoding="utf-8-sig").read()
    return json.loads(re.sub(r"^\s*/\*.*?\*/", "", s, flags=re.S))


molde = a.molde or "templates/product.json"
mp = os.path.join(a.tema, molde)
if not os.path.exists(mp):
    cands = glob.glob(os.path.join(a.tema, "templates", "product*.json"))
    sys.exit("No existe el molde %s. Plantillas de producto en el tema: %s" % (mp, [os.path.basename(c) for c in cands]))
ref = load_json(mp)

# secciones del molde que NO son custom-liquid: se conservan deshabilitadas
sections, order = {}, []
for k in ref.get("order", []):
    sec = ref["sections"].get(k, {})
    if sec.get("type") == "custom-liquid":
        continue
    sec = dict(sec)
    sec["disabled"] = True
    sections[k] = sec
    order.append(k)

problemas = []
for key, fname in [("ms_css", "css.liquid"), ("ms_html1", "bloque-1.liquid"), ("ms_html2", "bloque-2.liquid")]:
    p = os.path.join(a.blocks, fname)
    if not os.path.exists(p):
        sys.exit("Falta el bloque " + p)
    body = io.open(p, encoding="utf-8").read()
    if "PENDING::" in body:
        problemas.append("%s tiene PENDING:: sin cablear (correr cablear.py)" % fname)
    if "[[URL_CHECKOUT]]" in body and "--permitir-pendiente" not in sys.argv:
        problemas.append("%s tiene CTA con [[URL_CHECKOUT]]: correr cablear.py --checkout <URL> (o --permitir-pendiente si la URL no existe todavía)" % fname)
    if "{{" in body or "{%" in body:
        problemas.append("%s tiene una llave doble: Shopify lo parsea como Liquid y el push muere" % fname)
    if len(body.encode("utf-8")) > 50 * 1024:
        problemas.append("%s pesa más de 50 KB (%d KB)" % (fname, len(body.encode("utf-8")) // 1024))
    sections[key] = {"type": "custom-liquid", "settings": {"custom_liquid": body}}
    order.append(key)

if problemas:
    for x in problemas:
        print("  !!", x)
    sys.exit("no se escribió la plantilla")

out = os.path.join(a.tema, "templates", "product.%s.json" % a.sufijo)
doc = {"sections": sections, "order": order}
tmp = out + ".tmp"
io.open(tmp, "w", encoding="utf-8", newline="\n").write(json.dumps(doc, ensure_ascii=False, indent=2))
os.replace(tmp, out)
print("escrito:", out, os.path.getsize(out) // 1024, "KB")
print("push:  shopify theme push --store <tienda> --path \"%s\" --theme <id borrador> --only \"templates/product.%s.json\" --nodelete" % (a.tema, a.sufijo))
