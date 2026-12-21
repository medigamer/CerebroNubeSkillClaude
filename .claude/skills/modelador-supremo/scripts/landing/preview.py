# -*- coding: utf-8 -*-
"""Concatena css.liquid + bloque-1.liquid + bloque-2.liquid en _landing/preview.html para
iterar copy y precios sin tocar la tienda. Los PENDING::<slot> se apuntan a img/<slot>.png si
existe (así se ve con las imágenes locales) o a un placeholder gris.

Uso: python preview.py "<carpeta _landing>"
⚠️ No reproduce el pozo del div que cruza de bloque: la verificación final es contra Shopify.
"""
import io, os, re, sys

land = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
blocks = os.path.join(land, "blocks")
img = os.path.join(land, "img")
partes = []
for f in ["css.liquid", "bloque-1.liquid", "bloque-2.liquid"]:
    p = os.path.join(blocks, f)
    if not os.path.exists(p):
        sys.exit("falta " + p)
    partes.append(io.open(p, encoding="utf-8").read())
html = "\n".join(partes)

PH = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='400' height='300'>"
      "<rect width='100%' height='100%' fill='%23e5e5e5'/><text x='50%' y='50%' font-size='22' "
      "text-anchor='middle' fill='%23888' font-family='sans-serif'>SLOT</text></svg>")


def rep(m):
    slot = m.group(1)
    local = os.path.join(img, slot + ".png")
    if os.path.exists(local):
        return 'src="img/%s.png"' % slot
    return 'src="%s"' % PH.replace("SLOT", slot)


html = re.sub(r'src="PENDING::([A-Za-z0-9_]+)"', rep, html)
pend = len(re.findall(r"PENDING::", html))
out = os.path.join(land, "preview.html")
doc = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>preview</title></head><body style="margin:0">%s</body></html>' % html)
io.open(out, "w", encoding="utf-8", newline="\n").write(doc)
print("preview ->", out, "(%d KB)" % (len(doc.encode("utf-8")) // 1024))
if "{{" in html or "{%" in html:
    print("  !! hay una llave doble en los bloques: el push a Shopify va a fallar")
