# -*- coding: utf-8 -*-
"""Lista los temas de la tienda con su ID y su rol (MAIN = publicado, UNPUBLISHED = borrador).

Uso: python temas.py --tienda xxxx.myshopify.com
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shopify_lib import Shop  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--tienda", required=True)
a = ap.parse_args()

d = Shop(a.tienda).gql("{ themes(first: 30) { nodes { id name role updatedAt } } }", tag="temas")
for t in d["themes"]["nodes"]:
    gid = t["id"].split("/")[-1]
    marca = "  <- PUBLICADO (nunca pushear acá)" if t["role"] == "MAIN" else ""
    print("%-14s %-12s %s%s" % (gid, t["role"], t["name"], marca))
