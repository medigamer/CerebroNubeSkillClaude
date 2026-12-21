# -*- coding: utf-8 -*-
"""Verifica por API que la plantilla llegó al tema (el error del push no sale en el tail:
con --only, el archivo simplemente no aparece).

Uso: python verificar_plantilla.py --tienda xxxx.myshopify.com --tema <id> --archivo templates/product.<sufijo>.json
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_lib import Shop  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tienda", required=True)
ap.add_argument("--tema", required=True, help="ID numérico del tema")
ap.add_argument("--archivo", required=True)
a = ap.parse_args()

d = Shop(a.tienda).gql('{ theme(id: "gid://shopify/OnlineStoreTheme/%s") { name role files(filenames: ["%s"]) { nodes { filename size updatedAt } } } }'
                       % (a.tema, a.archivo), tag="verif")
t = d.get("theme")
if not t:
    sys.exit("No existe el tema %s en %s" % (a.tema, a.tienda))
nodes = t["files"]["nodes"]
if not nodes:
    sys.exit("La plantilla %s NO está en el tema '%s'. Capturá la salida entera del push: el error está arriba." % (a.archivo, t["name"]))
n = nodes[0]
print("OK  %s  %s bytes  %s  (tema '%s', %s)" % (n["filename"], n["size"], n["updatedAt"], t["name"], t["role"]))
