# -*- coding: utf-8 -*-
"""Prueba de humo, sin red y sin llaves: arma un producto ficticio en tests/_salida/ y pasa por
todo lo que se puede probar en local.

  1. preview.py       concatena los bloques de plantilla -> preview.html
  2. normalizar.py    sobre PNG sintéticos con alfa -> medidas exactas + versiones web
  3. exportar_html.py la vía HTML: index.html, landing.css, secciones sueltas, INSTRUCCIONES.md
  4. cablear.py       con un cdn_map.json falso -> cero PENDING
  5. ensamblar.py     con un tema de mentira -> templates/product.prueba.json válido
  6. render_chats.py  7 chats de ejemplo -> PNG 941x1672            (necesita Chrome)
  7. esporta.py       el PDF de bienvenida de ejemplo -> A4, 3 páginas (necesita Chrome + pymupdf)

Uso: python tests/smoke.py
"""
import io, json, os, re, shutil, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RAIZ, "tests", "_salida")
PY = sys.executable
fallos = []


def paso(nombre, cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd or RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ok = r.returncode == 0
    print(("OK   " if ok else "FALLO") + " " + nombre)
    if not ok:
        print(r.stdout[-1500:], r.stderr[-1500:])
        fallos.append(nombre)
    return ok, r.stdout


shutil.rmtree(OUT, ignore_errors=True)
land = os.path.join(OUT, "_landing")
os.makedirs(os.path.join(land, "blocks")); os.makedirs(os.path.join(land, "img"))
for f in ["css.liquid", "bloque-1.liquid", "bloque-2.liquid"]:
    shutil.copyfile(os.path.join(RAIZ, "plantillas", "landing", f), os.path.join(land, "blocks", f))

# --- 1. preview
paso("preview.py", [PY, os.path.join(RAIZ, "scripts", "landing", "preview.py"), land])
assert os.path.exists(os.path.join(land, "preview.html"))

# --- 2. normalizar: PNG sintéticos con alfa, medidas raras
try:
    from PIL import Image
    slots = re.findall(r'PENDING::([A-Za-z0-9_]+)', io.open(os.path.join(land, "blocks", "bloque-1.liquid"), encoding="utf-8").read()
                       + io.open(os.path.join(land, "blocks", "bloque-2.liquid"), encoding="utf-8").read())
    slots = sorted(set(slots))
    for s in slots:
        Image.new("RGBA", (1024, 1536) if s.endswith(("_45", "_916")) else (1536, 1024) if s.endswith("_169") else (1024, 1024),
                  (200, 120, 80, 128)).save(os.path.join(land, "img", s + ".png"))
    ok, out = paso("normalizar.py", [PY, os.path.join(RAIZ, "scripts", "imagenes", "normalizar.py"), "--dir", os.path.join(land, "img"),
                                     "--fondo", "FBF7F0", "--web", os.path.join(land, "img_web")])
    if ok:
        im = Image.open(os.path.join(land, "img", "hero_169.png"))
        assert im.size == (1920, 1080) and im.mode == "RGB", im.size
        im = Image.open(os.path.join(land, "img", "vistazo_01_45.png"))
        assert im.size == (1120, 1400), im.size
        assert os.path.exists(os.path.join(land, "img_web", "hero_169.jpg"))
except ImportError:
    print("SKIP  normalizar.py (falta pillow)"); slots = []

# --- 3. exportar_html
ok, out = paso("exportar_html.py", [PY, os.path.join(RAIZ, "scripts", "landing", "exportar_html.py"), land,
                                    "--out", os.path.join(OUT, "landing"), "--checkout", "https://pay.ejemplo.com/xyz"])
if ok:
    secs = [f for f in os.listdir(os.path.join(OUT, "landing")) if f.startswith("seccion-")]
    assert len(secs) >= 14, secs
    idx = io.open(os.path.join(OUT, "landing", "index.html"), encoding="utf-8").read()
    assert "PENDING::" not in idx and "[[URL_CHECKOUT]]" not in idx
    print("      %d secciones, index sin PENDING ni [[URL_CHECKOUT]]" % len(secs))

# --- 4. cablear con mapa falso
mapa = {s: {"url": "https://cdn.shopify.com/s/files/1/0000/0000/files/x_%s.png?v=1" % s, "w": 1, "h": 1} for s in slots}
io.open(os.path.join(land, "cdn_map.json"), "w", encoding="utf-8").write(json.dumps(mapa))
ok, out = paso("cablear.py", [PY, os.path.join(RAIZ, "scripts", "landing", "cablear.py"), land, "--checkout", "https://pay.ejemplo.com/xyz"])
if ok:
    b = io.open(os.path.join(land, "cableado", "bloque-1.liquid"), encoding="utf-8").read()
    assert "PENDING::" not in b and "&width=1400" in b
    b2 = io.open(os.path.join(land, "cableado", "bloque-2.liquid"), encoding="utf-8").read()
    assert "[[URL_CHECKOUT]]" not in b2 and "https://pay.ejemplo.com/xyz" in b2

# --- 5. ensamblar con tema de mentira
tema = os.path.join(OUT, "tema")
os.makedirs(os.path.join(tema, "templates"))
io.open(os.path.join(tema, "templates", "product.json"), "w", encoding="utf-8").write(
    '/*\n * comentario de Shopify\n */\n' + json.dumps({"sections": {"main": {"type": "product-information", "settings": {}},
                                                              "recos": {"type": "product-recommendations", "settings": {}}},
                                                 "order": ["main", "recos"]}))
ok, out = paso("ensamblar.py", [PY, os.path.join(RAIZ, "scripts", "shopify", "ensamblar.py"), "--tema", tema,
                                "--sufijo", "prueba", "--blocks", os.path.join(land, "cableado")])
if ok:
    d = json.load(io.open(os.path.join(tema, "templates", "product.prueba.json"), encoding="utf-8"))
    assert d["order"] == ["main", "recos", "ms_css", "ms_html1", "ms_html2"], d["order"]
    assert d["sections"]["main"]["disabled"] is True
    assert "{{" not in json.dumps(d["sections"]["ms_html2"]["settings"]["custom_liquid"])

# --- 6. testimonios
tst = os.path.join(OUT, "testimonios")
ok, out = paso("render_chats.py", [PY, os.path.join(RAIZ, "plantillas", "testimonios", "render_chats.py"),
                                   "--chats", os.path.join(RAIZ, "plantillas", "testimonios", "chats.example.py"),
                                   "--out", tst, "--assets", os.path.join(RAIZ, "plantillas", "testimonios", "assets_chat"),
                                   "--idioma", "HOY", "Mensaje"])
if ok:
    pngs = [f for f in os.listdir(tst) if f.endswith(".png")]
    assert len(pngs) == 7, pngs

# --- 7. bienvenida
bv = os.path.join(OUT, "producto", "Bienvenida", "build")
os.makedirs(bv)
for f in ["index.html", "estilo.css", "esporta.py", "bienvenida.json"]:
    shutil.copyfile(os.path.join(RAIZ, "plantillas", "bienvenida", f), os.path.join(bv, f))
cfg = json.load(io.open(os.path.join(bv, "bienvenida.json"), encoding="utf-8"))
cfg["nombre_pdf"] = "Prueba - Bienvenida.pdf"
cfg["frases_exigidas"] = ["BIENVENIDA Y NOTAS DE COMPRA", "Gracias por tu confianza", "48 horas", "TUS REGALOS"]
io.open(os.path.join(bv, "bienvenida.json"), "w", encoding="utf-8").write(json.dumps(cfg, ensure_ascii=False))
ok, out = paso("esporta.py", [PY, os.path.join(bv, "esporta.py")], cwd=bv)
if ok:
    assert os.path.exists(os.path.join(OUT, "producto", "Prueba - Bienvenida.pdf"))
    assert "paginas: 3" in out, out

print("\n" + ("TODO OK — salida en %s" % OUT if not fallos else "FALLARON: %s" % fallos))
sys.exit(1 if fallos else 0)
