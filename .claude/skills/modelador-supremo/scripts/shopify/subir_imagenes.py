# -*- coding: utf-8 -*-
"""Sube las imágenes de una landing a Shopify Files y escribe el mapa slot -> URL del CDN.

Flujo (Admin API):  stagedUploadsCreate -> curl -F (parámetros primero, file al FINAL) ->
fileCreate (alt = prefijo+slot) -> poll hasta READY -> image.url

IDEMPOTENTE: antes de subir lista lo que ya está en Files con ese prefijo (por CREATED_AT
descendente, cruzando por alt EXACTO — la búsqueda `alt:pref*` no funciona) y lo suma al
mapa; sube solo lo que falta. Reintentar tras un corte de red no duplica.

Nunca por el admin: si ya existe un archivo con ese nombre, Shopify le agrega un UUID y el
nombre limpio sigue devolviendo 200 sirviendo el archivo VIEJO.

Uso:
  python subir_imagenes.py --tienda xxxx.myshopify.com --dir <_landing/img> --prefijo <slug>_<idioma>_ --mapa <_landing/cdn_map.json>
  python subir_imagenes.py ... --reemplazar hero_169      # fileDelete + resubir ese slot
"""
import argparse, glob, io, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_lib import Shop  # noqa: E402


def leer_mapa(p):
    return json.load(io.open(p, encoding="utf-8")) if os.path.exists(p) else {}


def escribir_mapa(p, m):
    tmp = p + ".tmp"
    io.open(tmp, "w", encoding="utf-8", newline="\n").write(json.dumps(m, ensure_ascii=False, indent=2, sort_keys=True))
    os.replace(tmp, p)


def en_files(shop, prefijo):
    """slot -> {id, url, estado} de lo que ya vive en Files con ese prefijo."""
    q = ('{ files(first:100, query:"%s", sortKey:CREATED_AT, reverse:true) '
         '{ nodes { id alt fileStatus ... on MediaImage { image { url width height } } } } }' % prefijo.rstrip("_-"))
    out = {}
    for n in shop.gql(q, tag="lista")["files"]["nodes"]:
        alt = n.get("alt") or ""
        if alt.startswith(prefijo) and alt[len(prefijo):] not in out:
            img = n.get("image") or {}
            out[alt[len(prefijo):]] = {"id": n["id"], "url": img.get("url"), "w": img.get("width"),
                                       "h": img.get("height"), "estado": n.get("fileStatus")}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tienda", required=True)
    ap.add_argument("--dir", required=True, help="carpeta con los PNG (el nombre sin extensión es el slot)")
    ap.add_argument("--prefijo", required=True, help="ej. guia_it_ — nombre parlante y prefijado por producto e idioma")
    ap.add_argument("--mapa", required=True, help="cdn_map.json de salida")
    ap.add_argument("--reemplazar", nargs="*", default=[], help="slots a borrar de Files y resubir")
    ap.add_argument("--lote", type=int, default=6)
    a = ap.parse_args()

    shop = Shop(a.tienda)
    paths = {os.path.splitext(os.path.basename(p))[0]: p
             for p in sorted(glob.glob(os.path.join(a.dir, "*.png")))}
    for s, p in paths.items():
        if "," in os.path.basename(p):
            sys.exit("El nombre tiene coma y rompe curl -F: " + p)
    if not paths:
        sys.exit("No hay PNG en " + a.dir)

    mapa = leer_mapa(a.mapa)
    previos = en_files(shop, a.prefijo)

    # --- reemplazos: fileDelete, sacar del mapa
    for s in a.reemplazar:
        if s in previos:
            shop.gql('mutation { fileDelete(fileIds: ["%s"]) { deletedFileIds userErrors { message } } }' % previos[s]["id"],
                     mutacion=True, tag="del")
            print("borrado en Files:", s)
            del previos[s]
        mapa.pop(s, None)

    for s, v in previos.items():
        if s in paths and v["url"]:
            mapa[s] = {"url": v["url"], "w": v["w"], "h": v["h"]}
    pendientes = [(s, p) for s, p in paths.items() if s not in mapa]
    print("%d en disco · %d ya en Files · %d por subir" % (len(paths), len(paths) - len(pendientes), len(pendientes)))
    if not pendientes:
        escribir_mapa(a.mapa, mapa)
        print("mapa ->", a.mapa)
        return

    ids = {}
    for i in range(0, len(pendientes), a.lote):
        lote = pendientes[i:i + a.lote]
        ins = ",".join('{filename:"%s%s.png",mimeType:"image/png",resource:IMAGE,httpMethod:POST,fileSize:"%d"}'
                       % (a.prefijo, s, os.path.getsize(p)) for s, p in lote)
        su = shop.gql("mutation { stagedUploadsCreate(input:[%s]) { stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }" % ins,
                      mutacion=True, tag="staged")["stagedUploadsCreate"]
        if su["userErrors"]:
            sys.exit("stagedUploadsCreate: %s" % su["userErrors"])
        recursos = []
        for (s, p), t in zip(lote, su["stagedTargets"]):
            cmd = ["curl", "-s", "-o", os.devnull, "-w", "%{http_code}", "-X", "POST", t["url"]]
            for prm in t["parameters"]:
                cmd += ["-F", "%s=%s" % (prm["name"], prm["value"])]
            cmd += ["-F", "file=@%s" % p]                     # el file SIEMPRE al final
            r = subprocess.run(cmd, capture_output=True, text=True)
            code = r.stdout.strip()
            if code not in ("200", "201", "204"):
                sys.exit("subida fallida %s -> HTTP %s %s" % (s, code, r.stderr[:200]))
            recursos.append((s, t["resourceUrl"]))
            print("  subido  %s%s" % (a.prefijo, s))
        fc = ",".join('{originalSource:"%s",contentType:IMAGE,alt:"%s%s"}' % (ru, a.prefijo, s) for s, ru in recursos)
        d = shop.gql("mutation { fileCreate(files:[%s]) { files { id alt fileStatus } userErrors { field message } } }" % fc,
                     mutacion=True, tag="filecreate")["fileCreate"]
        if d["userErrors"]:
            sys.exit("fileCreate: %s" % d["userErrors"])
        for f in d["files"]:
            ids[f["alt"][len(a.prefijo):]] = f["id"]

    print("esperando a que Shopify procese %d imágenes..." % len(ids))
    for _ in range(30):
        time.sleep(6)
        d = shop.gql('{ nodes(ids:[%s]) { ... on MediaImage { id alt fileStatus image { url width height } } } }'
                     % ",".join('"%s"' % i for i in ids.values()), tag="poll")
        listos = 0
        for n in d["nodes"]:
            if n and n.get("fileStatus") == "READY" and n.get("image"):
                s = n["alt"][len(a.prefijo):]
                mapa[s] = {"url": n["image"]["url"], "w": n["image"]["width"], "h": n["image"]["height"]}
                listos += 1
        print("  READY %d/%d" % (listos, len(ids)))
        if listos == len(ids):
            break
    faltan = [s for s in ids if s not in mapa]
    escribir_mapa(a.mapa, mapa)
    print("mapa -> %s (%d slots)" % (a.mapa, len(mapa)))
    if faltan:
        sys.exit("no llegaron a READY: %s — volvé a correr el script (es idempotente)" % faltan)


if __name__ == "__main__":
    main()
