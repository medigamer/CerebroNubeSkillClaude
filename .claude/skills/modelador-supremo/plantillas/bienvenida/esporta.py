# -*- coding: utf-8 -*-
"""
index.html -> Chrome headless -> PDF, y después lo comprueba.

Se copia entero a <producto>/Bienvenida/build/ junto con index.html, estilo.css y
bienvenida.json. Lee TODO de bienvenida.json:
  nombre_pdf          nombre del archivo final
  destino             carpeta relativa a build/ donde va el PDF ("" = la carpeta madre,
                      dos niveles arriba). El PDF terminado va a la vista, no en build/.
  frases_exigidas     nombre del producto, ojo de portada, "48", cada entregable y cada
                      regalo por su título, email e instagram
  pies                inicio (sin espacios, mayúsculas) de los textos de las barras del pie,
                      para excluirlos del chequeo de "texto tapado"
  diacriticas_ajenas  letras que NO pueden aparecer (rastros del idioma en que se pensó):
                      "ñ¿¡" si se escribió pensando en español, "ěščřžůťďň" si se portó del checo
  paginas             [mín, máx]

Uso:  python esporta.py            (desde build/ o desde donde sea)
Requiere Chrome y `pip install pymupdf`.
"""
import io, json, os, re, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(io.open(os.path.join(AQUI, "bienvenida.json"), encoding="utf-8"))

destino = CFG.get("destino", "..")
FUERA = os.path.normpath(os.path.join(AQUI, destino)) if destino else os.path.dirname(os.path.dirname(AQUI))
SALIDA = os.path.join(FUERA, CFG["nombre_pdf"])


def chrome():
    for c in [os.environ.get("CHROME_PATH"),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser"),
              shutil.which("chrome")]:
        if c and os.path.exists(c):
            return c
    sys.exit("No encuentro Chrome. Instalalo o exportá CHROME_PATH con la ruta del ejecutable.")


def renderizar():
    if os.path.exists(SALIDA):
        os.remove(SALIDA)
    src = os.path.join(AQUI, "index.html")
    subprocess.run(
        [chrome(), "--headless=new", "--disable-gpu",
         "--print-to-pdf=" + SALIDA, "--no-pdf-header-footer",
         "--virtual-time-budget=6000",
         "file:///" + src.replace("\\", "/")],
        capture_output=True, timeout=180)
    return os.path.exists(SALIDA)


def comprobar():
    try:
        import pymupdf
    except ImportError:
        sys.exit("Falta pymupdf: python -m pip install pymupdf")
    d = pymupdf.open(SALIDA)
    paginas = d.page_count
    print("paginas: %d" % paginas)
    ancho, alto = d[0].rect.width, d[0].rect.height
    print("tamano : %.1f x %.1f pt  (A4 = 595.3 x 841.9)" % (ancho, alto))
    texto = "".join(p.get_text() for p in d)
    for n in range(paginas):
        d[n].get_pixmap(dpi=95).save(os.path.join(AQUI, "_p%d.png" % n))
    d.close()

    ok = True
    lo, hi = CFG.get("paginas", [2, 4])
    if not (lo <= paginas <= hi):
        print("  [!] cantidad de paginas inesperada"); ok = False
    if abs(ancho - 595.3) > 3 or abs(alto - 841.9) > 3:
        print("  [!] no es A4"); ok = False

    # Los títulos llevan letter-spacing y PyMuPDF los extrae letra por letra
    # ("B I E N V E N I D A"), así que la comparación se hace sin espacios.
    plano = re.sub(r"\s+", "", texto)
    faltan = [f for f in CFG["frases_exigidas"] if re.sub(r"\s+", "", f) not in plano]
    if faltan:
        print("  [!] frases que NO aparecen en el PDF:")
        for f in faltan:
            print("       -", f)
        ok = False
    else:
        n = len(CFG["frases_exigidas"])
        print("frases exigidas: %d/%d presentes" % (n, n))

    # que ningún texto quede TAPADO por la barra del pie (17mm)
    PIE_PT = 17 * 72 / 25.4
    pies = tuple(re.sub(r"\s+", "", p).upper() for p in CFG.get("pies", []))
    tapados = []
    d2 = pymupdf.open(SALIDA)
    for n in range(paginas):
        limite = d2[n].rect.height - PIE_PT
        for b in d2[n].get_text("blocks"):
            y1, txt = b[3], b[4]
            if y1 > limite + 1 and txt.strip():
                if pies and re.sub(r"\s+", "", txt).upper().startswith(pies):
                    continue
                tapados.append((n, round(y1 - limite, 1), txt.strip()[:60]))
    d2.close()
    if tapados:
        print("  [!] texto TAPADO por la barra del pie (o un pie que no está en `pies`):")
        for n, exceso, t in tapados:
            print("       pag %d  +%.1f pt  %r" % (n, exceso, t))
        ok = False
    else:
        print("nada tapado por el pie: ok")

    ajenas = CFG.get("diacriticas_ajenas") or ""
    if ajenas:
        restos = sorted(set(re.findall(r"\S*[" + re.escape(ajenas) + r"]\S*", texto)))
        print("rastros de otro idioma:", restos or "ninguno")
        if restos:
            ok = False

    print("palabras:", len(texto.split()))
    return ok


if __name__ == "__main__":
    if not renderizar():
        print("FALLO el render"); sys.exit(1)
    print("PDF ->", SALIDA)
    print("bytes:", os.path.getsize(SALIDA))
    print()
    sys.exit(0 if comprobar() else 1)
