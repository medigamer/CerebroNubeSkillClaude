# -*- coding: utf-8 -*-
"""Saca la captura larga (celular, 390 px) de cada formato-N.html de esta carpeta.

uso:  python _capturas.py            -> todas
      python _capturas.py 3 6        -> solo esos formatos
Deja  largas/formato-N.jpg           (con las etiquetas de bloque visibles)
"""
import sys, os, glob, subprocess, tempfile, shutil
from PIL import Image, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
def _chrome():
    cands = [os.environ.get("CHROME_PATH") or os.environ.get("CHROME"), shutil.which("chrome"), shutil.which("google-chrome"),
             shutil.which("chromium"), r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in cands:
        if c and os.path.exists(c):
            return c
    sys.exit("No encuentro Chrome: definí la variable de entorno CHROME con su ruta.")


CHROME = _chrome()
ALTO = 16000
Image.MAX_IMAGE_PIXELS = None


def capturar(n):
    html = os.path.join(AQUI, "formato-%s.html" % n)
    if not os.path.exists(html):
        print("formato-%s: no existe" % n)
        return
    tmp = tempfile.mkdtemp(prefix="cap_")
    png = os.path.join(tmp, "f.png")
    url = "file:///" + html.replace("\\", "/") + "?captura=1&etiquetas=1"
    # Chrome sin ventana no baja de ~500 px de ancho: la pagina va dentro de un iframe de 390 px
    # y despues se recorta esa franja.
    marco = os.path.join(tmp, "marco.html")
    with open(marco, "w", encoding="utf-8") as f:
        f.write('<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff">'
                '<iframe src="%s" style="display:block;width:390px;height:%dpx;border:0"></iframe>'
                % (url, ALTO))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                    "--allow-file-access-from-files",
                    "--user-data-dir=" + os.path.join(tmp, "prof"), "--window-size=600,%d" % ALTO,
                    "--virtual-time-budget=8000", "--screenshot=" + png,
                    "file:///" + marco.replace("\\", "/")],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    im = Image.open(png).convert("RGB")
    im = im.crop((0, 0, 390, im.size[1]))
    w, h = im.size
    fondo = Image.new("RGB", im.size, im.getpixel((w // 2, h - 1)))
    caja = ImageChops.difference(im, fondo).getbbox()
    util = min(h, caja[3]) if caja else h
    im = im.crop((0, 0, w, util))
    os.makedirs(os.path.join(AQUI, "largas"), exist_ok=True)
    out = os.path.join(AQUI, "largas", "formato-%s.jpg" % n)
    im.save(out + ".tmp", "JPEG", quality=82, optimize=True)
    os.replace(out + ".tmp", out)
    aviso = "  <-- puede estar cortada (llega al tope)" if util >= ALTO - 20 else ""
    print("formato-%s: %d x %d px, %d KB%s" % (n, w, util, os.path.getsize(out) // 1024, aviso))
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    cuales = sys.argv[1:] or sorted(
        os.path.basename(p)[8:-5] for p in glob.glob(os.path.join(AQUI, "formato-*.html")))
    for n in cuales:
        capturar(n)
