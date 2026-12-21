#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar.py — genera las paginas de un ebook con gpt-image-2.5-ext via APIMART.

Solo libreria estandar: no necesita pip install.

    python generar.py paginas.json --dir ./build --todo
    python generar.py paginas.json --dir ./build --faltantes
    python generar.py paginas.json --dir ./build --solo p001,p002,p003

La clave se busca en este orden:
    1. variable de entorno APIMART_API_KEY
    2. ~/.claude/.env          (linea APIMART_API_KEY=...)
    3. ./.env                  (lo mismo, para un proyecto suelto)
    4. ./apimart.key           (solo la key, una linea)

Formato de paginas.json:

{
  "proyecto": "Nombre del ebook",
  "size": "2:3",
  "referencia": "./ref/portada.jpg",        # opcional: ancla visual (jpg/png)
  "estilo": "Editorial ebook page, ...",    # se antepone a TODOS los prompts
  "paginas": [
    {"id": "p001", "nombre": "portada",  "prompt": "..."},
    {"id": "p002", "nombre": "indice",   "prompt": "...", "size": "2:3"},
    {"id": "p003", "nombre": "item01_1", "prompt": "...", "referencia": "./ref/otra.jpg"}
  ]
}

Cada pagina se guarda como <dir>/<id>_<nombre>.png y el PDF se arma despues con
armar_pdf.py, que ordena por el id.
"""

import argparse
import base64
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = os.environ.get("APIMART_BASE", "https://api.apimart.ai/v1")
MODELO = os.environ.get("APIMART_MODEL", "gpt-image-2.5-ext")
PRECIO = 0.0085  # USD por imagen, medido

RATIOS = ("1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3", "5:4", "4:5", "21:9", "auto")

# El techo real de texto literal por pagina. Arriba de esto el modelo rompe
# palabras y cambia numeros. No se negocia: se parte la pagina en dos.
TOPE_TEXTO = 450
AVISO_TEXTO = 380


# --------------------------------------------------------------------- clave

def clave():
    """APIMART_API_KEY del entorno, o de ~/.claude/.env, ./.env o ./apimart.key."""
    k = os.environ.get("APIMART_API_KEY")
    if k and k.strip():
        return k.strip()
    for p in (os.path.expanduser("~/.claude/.env"), "./.env", "./apimart.key"):
        try:
            with io.open(p, encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if not linea or linea.startswith("#"):
                        continue
                    if linea.startswith("APIMART_API_KEY") or p.endswith("apimart.key"):
                        v = linea.split("=", 1)[-1].strip().strip('"').strip("'")
                        if v:
                            return v
        except OSError:
            pass
    return None


# ----------------------------------------------------------------- utilidades

def normalizar_size(s):
    if not s:
        return None
    s = str(s).strip().lower()
    if s in RATIOS:
        return s
    m = re.match(r"^(\d+)\s*[x×]\s*(\d+)$", s)
    if m:
        w, h = int(m.group(1)), int(m.group(2))
        mejor, dif = "auto", 9e9
        for r in RATIOS[:-1]:
            a, b = r.split(":")
            d = abs((w / float(h)) - (int(a) / float(b)))
            if d < dif:
                mejor, dif = r, d
        return mejor
    return None


def medir(prompt):
    """Cuenta los caracteres de texto literal: lo que va entre comillas dobles."""
    return sum(len(x) for x in re.findall(r'"([^"]*)"', prompt))


def datauri(ruta):
    if not ruta:
        return None
    if ruta.startswith(("data:", "http://", "https://")):
        return ruta
    with io.open(ruta, "rb") as f:
        raw = f.read()
    tipo = "image/png" if ruta.lower().endswith(".png") else "image/jpeg"
    return "data:%s;base64,%s" % (tipo, base64.b64encode(raw).decode())


def post(path, payload, key, timeout=180):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8") if payload is not None else None,
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        method="POST" if payload is not None else "GET",
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


# ------------------------------------------------------------------ generacion

def una(pag, cfg, destino, key, log):
    prompt = (cfg.get("estilo", "").strip() + "\n" + pag["prompt"].strip()).strip()
    size = normalizar_size(pag.get("size") or cfg.get("size")) or "2:3"
    ref = pag.get("referencia", cfg.get("referencia"))

    payload = {"model": MODELO, "prompt": prompt, "n": 1, "size": size}
    if ref:
        try:
            payload["image"] = [datauri(ref)]
        except OSError:
            log("  %s: no pude leer la referencia %s, sigo sin ella" % (pag["id"], ref))

    try:
        j = post("/images/generations", payload, key)
    except (urllib.error.URLError, ValueError, OSError) as e:
        log("  %s: error al enviar (%s)" % (pag["id"], e))
        return None

    d = j.get("data")
    tarea = (d[0] if isinstance(d, list) and d else d) or {}
    tid = tarea.get("task_id")
    if not tid:
        log("  %s: sin task_id -> %s" % (pag["id"], json.dumps(j)[:200]))
        return None

    for _ in range(90):
        time.sleep(4)
        try:
            t = post("/tasks/" + tid, None, key, timeout=60)
        except (urllib.error.URLError, ValueError, OSError):
            continue
        dd = t.get("data") or t
        st = (dd.get("status") or dd.get("state") or "").lower()
        if st in ("completed", "succeeded", "success", "done"):
            m = re.search(r'https?://[^"\\ ]+?\.(?:png|jpg|jpeg|webp)', json.dumps(dd))
            if not m:
                log("  %s: termino sin URL de imagen" % pag["id"])
                return None
            with urllib.request.urlopen(m.group(0), timeout=240) as r, \
                    io.open(destino, "wb") as f:
                f.write(r.read())
            return float(dd.get("cost") or PRECIO)
        if st in ("failed", "error", "cancelled", "rejected"):
            # Las tareas rechazadas por el filtro de seguridad NO se cobran:
            # reescribir el prompt y reintentar es gratis.
            log("  %s: RECHAZADA -> %s" % (pag["id"], json.dumps(dd)[:220]))
            return None
    log("  %s: timeout esperando la tarea" % pag["id"])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--dir", default="./build")
    ap.add_argument("--todo", action="store_true", help="genera todas (vuelve a pagar)")
    ap.add_argument("--faltantes", action="store_true", help="solo las que no existen")
    ap.add_argument("--solo", default="", help="lista de ids: p001,p002")
    ap.add_argument("--jobs", type=int, default=5)
    ap.add_argument("--medir", action="store_true", help="solo mide el texto, no genera")
    a = ap.parse_args()

    with io.open(a.json, encoding="utf-8") as f:
        cfg = json.load(f)
    pags = cfg["paginas"]
    os.makedirs(a.dir, exist_ok=True)

    def ruta(p):
        return os.path.join(a.dir, "%s_%s.png" % (p["id"], p.get("nombre", "pag")))

    # ---- medidor: el gate que evita pagar 100 paginas con palabras rotas
    print("\nmedidor de texto (tope %d, aviso %d)" % (TOPE_TEXTO, AVISO_TEXTO))
    excede = []
    for p in pags:
        n = medir(cfg.get("estilo", "")) * 0 + medir(p["prompt"])
        marca = "  " if n <= AVISO_TEXTO else ("!!" if n > TOPE_TEXTO else " ~")
        print("  %s %-28s %4d" % (marca, p["id"] + " " + p.get("nombre", ""), n))
        if n > TOPE_TEXTO:
            excede.append((p["id"], n))
    if excede:
        print("\n  %d pagina(s) pasan el tope. Hay que sacar texto o partirlas en dos:" % len(excede))
        for i, n in excede:
            print("    %s  %d caracteres" % (i, n))
        if not a.medir:
            print("\n  No genero nada. Arregla el JSON y volve a correr.")
            return 2
    if a.medir:
        return 0

    # ---- que paginas toca generar
    if a.solo:
        ids = [x.strip() for x in a.solo.split(",") if x.strip()]
        lote = [p for p in pags if p["id"] in ids]
    elif a.faltantes:
        lote = [p for p in pags if not os.path.exists(ruta(p))]
    elif a.todo:
        lote = list(pags)
    else:
        print("\nElegi --todo, --faltantes o --solo p001,p002")
        return 2

    if not lote:
        print("\nNada que generar: estan todas.")
        return 0

    key = clave()
    if not key:
        print("\nFalta la clave de APIMART.")
        print("Va en ~/.claude/.env, en una linea:   APIMART_API_KEY=tu-key")
        print("La saca cada uno en apimart.ai -> API Keys.")
        return 2

    print("\ngenerando %d pagina(s), %d en paralelo, ~$%.4f" %
          (len(lote), a.jobs, len(lote) * PRECIO))
    lineas = []

    def log(s):
        lineas.append(s)

    def tarea(p):
        c = una(p, cfg, ruta(p), key, log)
        print("  %s %s" % ("OK" if c is not None else "--", p["id"]))
        sys.stdout.flush()
        return c

    t0 = time.time()
    with ThreadPoolExecutor(max_workers=max(1, a.jobs)) as ex:
        costos = list(ex.map(tarea, lote))

    ok = [c for c in costos if c is not None]
    print("\n  listas: %d de %d   ·   costo: $%.4f   ·   %d s" %
          (len(ok), len(lote), sum(ok), int(time.time() - t0)))
    if lineas:
        print("\n  detalle:")
        for l in lineas:
            print("  " + l)
    if len(ok) < len(lote):
        print("\n  Para reintentar solo lo que falta: --faltantes")
        print("  Si alguna salio RECHAZADA, reescribi ese prompt (no se cobro) y reintenta.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
