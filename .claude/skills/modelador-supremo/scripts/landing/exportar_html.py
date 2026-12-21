# -*- coding: utf-8 -*-
"""Vía HTML: exporta la landing para pegarla en cualquier constructor (Elementor, Webflow, Wix,
Systeme, Hotmart Pages, Framer...).

Sale:
  <out>/index.html                 la página entera (CSS + los dos bloques), con img/ relativo
  <out>/landing.css                el CSS solo (bloque 1 sin la etiqueta style)
  <out>/seccion-NN-<nombre>.html   cada sección por separado, para constructores por bloques
  <out>/img/                       las imágenes (las livianas de normalizar.py --web si existen)
  <out>/INSTRUCCIONES.md           cómo pegarlo

Uso: python exportar_html.py "<carpeta _landing>" --out "<producto>/landing" [--checkout URL]
"""
import argparse, glob, io, os, re, shutil, unicodedata

ap = argparse.ArgumentParser()
ap.add_argument("land")
ap.add_argument("--out", required=True)
ap.add_argument("--checkout", default=None, help="URL de checkout para reemplazar [[URL_CHECKOUT]]")
a = ap.parse_args()

blocks = os.path.join(a.land, "blocks")
img_src = os.path.join(a.land, "img")
web_src = os.path.join(a.land, "img_web")
out = a.out
os.makedirs(os.path.join(out, "img"), exist_ok=True)

def leer(f):
    s = io.open(os.path.join(blocks, f), encoding="utf-8").read()
    # los encabezados de bloque (comentarios multilínea con notas internas) no viajan al constructor
    return re.sub(r"<!-- ={20,}\n.*?-->\n?", "", s, flags=re.S)


css, b1, b2 = leer("css.liquid"), leer("bloque-1.liquid"), leer("bloque-2.liquid")

# imágenes: prefiere las livianas
imgs = {}
for p in glob.glob(os.path.join(img_src, "*.png")):
    slot = os.path.splitext(os.path.basename(p))[0]
    wp = os.path.join(web_src, slot + ".jpg")
    src = wp if os.path.exists(wp) else p
    dst = os.path.join(out, "img", slot + os.path.splitext(src)[1])
    shutil.copyfile(src, dst)
    imgs[slot] = "img/" + os.path.basename(dst)

faltan = set()


def rep(m):
    s = m.group(1)
    if s in imgs:
        return 'src="%s"' % imgs[s]
    faltan.add(s)
    return 'src="img/%s.png"' % s


b1 = re.sub(r'src="PENDING::([A-Za-z0-9_]+)"', rep, b1)
b2 = re.sub(r'src="PENDING::([A-Za-z0-9_]+)"', rep, b2)
if a.checkout:
    b2 = b2.replace("[[URL_CHECKOUT]]", a.checkout)

css_solo = re.sub(r"^.*?<style>", "", css, count=1, flags=re.S).replace("</style>", "").strip()
io.open(os.path.join(out, "landing.css"), "w", encoding="utf-8", newline="\n").write(css_solo + "\n")

doc = ('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Landing</title><link rel="stylesheet" href="landing.css"></head><body style="margin:0">\n%s\n%s\n</body></html>' % (b1, b2))
io.open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n").write(doc)

# secciones sueltas: se parten por los comentarios "==== N. NOMBRE ===="
todo = b1 + "\n" + b2
partes = re.split(r"(?=<!-- ============ \d+\. )", todo)
n_sec = 0
for parte in partes:
    m = re.match(r"<!-- ============ (\d+)\. ([^=]+?) ={3,}", parte)
    if not m:
        continue
    num, nombre = int(m.group(1)), m.group(2).strip()
    slug = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode().lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")[:30]
    # cortar el script del timer y los cierres de div, que no son de ninguna sección
    parte = parte.split("</div><!-- /.vg-lp -->")[0]
    cuerpo = '<div class="vg-lp">\n%s\n</div>\n' % parte.strip()
    io.open(os.path.join(out, "seccion-%02d-%s.html" % (num, slug)), "w", encoding="utf-8", newline="\n").write(cuerpo)
    n_sec += 1

timer = re.search(r"<script>.*?</script>", b2, re.S)
if timer:
    io.open(os.path.join(out, "contador.js.html"), "w", encoding="utf-8", newline="\n").write(timer.group(0) + "\n")

instr = """# Cómo pegar esta landing en tu constructor

Tenés tres formas, de más simple a más manual:

## 1. Constructores que aceptan una página HTML completa
(Hotmart Pages «HTML», Systeme «código», Carrd «embed», hosting propio)
Subí `index.html`, `landing.css` y la carpeta `img/` juntos. Listo.

## 2. Constructores por bloques (Elementor, Webflow, Wix, Framer, Squarespace)
1. **El CSS** va UNA sola vez, en el «CSS personalizado» de la página o dentro de una etiqueta
   `<style>` en el head. Es el contenido de `landing.css`.
2. **Cada sección** es un archivo `seccion-NN-<nombre>.html`. Agregá un bloque «HTML» / «código
   embebido» por sección, en orden (01, 02, 03…), y pegá adentro el contenido del archivo.
3. **Las imágenes**: subí la carpeta `img/` al gestor de medios del constructor y reemplazá en cada
   sección las rutas `img/<nombre>` por la URL que te dé el constructor. (Buscar `src="img/`.)
4. **El contador** (`contador.js.html`) va en un bloque HTML al final de la página. Algunos
   constructores bloquean scripts: si no corre, sacá el bloque del contador de la sección de
   oferta y dejá la urgencia solo en el texto.

## 3. Rehacerla con los bloques nativos del constructor
Si preferís no pegar código, `index.html` abierto en el navegador es la maqueta exacta que hay que
reproducir: misma estructura de secciones, mismos textos, mismas imágenes en el mismo orden.

## Antes de publicar, verificá
- Los **tres botones de compra** apuntan a tu checkout (buscá `href=` en las secciones de oferta y
  CTA final). %s
- Ningún `src="img/` quedó sin reemplazar.
- El hero entra completo sin scroll en un celular (375 px de ancho).
- Sin scroll horizontal en celular ni en computadora.
- Abrí la página con el traductor del navegador activado: si algo pierde sentido traducido, el
  copy no lo tenía.
""" % ("Ya están cableados a %s." % a.checkout if a.checkout else "Todavía dicen `[[URL_CHECKOUT]]`: reemplazalo por tu URL.")
io.open(os.path.join(out, "INSTRUCCIONES.md"), "w", encoding="utf-8", newline="\n").write(instr)

print("exportado -> %s  (%d secciones, %d imágenes)" % (out, n_sec, len(imgs)))
if faltan:
    print("  !! sin imagen en img/: %s" % sorted(faltan))
