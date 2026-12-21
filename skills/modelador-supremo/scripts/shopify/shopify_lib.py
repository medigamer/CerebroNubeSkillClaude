# -*- coding: utf-8 -*-
"""Envoltorio mínimo del CLI de Shopify para la Admin API (GraphQL).

- Encuentra el ejecutable aunque sea el shim de npm en Windows (`shopify.cmd`): llamarlo
  como "shopify" desde Python falla con WinError 2.
- `store execute` necesita --allow-mutations para escribir, y SIEMPRE --output-file:
  capturar stdout trunca el JSON.
- La salida no lleva el envoltorio `data`.
- El JSON puede venir con BOM: se abre con utf-8-sig.
"""
import io, json, os, shutil, subprocess, sys, tempfile


def shopify_bin():
    for c in ["shopify", "shopify.cmd"]:
        p = shutil.which(c)
        if p:
            return p
    for c in [os.path.join(os.environ.get("APPDATA", ""), "npm", "shopify.cmd"),
              "/usr/local/bin/shopify", "/opt/homebrew/bin/shopify"]:
        if c and os.path.exists(c):
            return c
    sys.exit("No encuentro el CLI de Shopify. Instalalo: npm install -g @shopify/cli@latest")


def validar_tienda(t):
    if not t or not t.endswith(".myshopify.com"):
        sys.exit("La tienda tiene que ser el dominio permanente xxxx.myshopify.com (el vanity falla con "
                 "'not authorized'). Sacalo con: python scripts/shopify/dominio.py https://tu-dominio.com")
    return t


class Shop:
    def __init__(self, tienda):
        self.tienda = validar_tienda(tienda)
        self.bin = shopify_bin()
        self.tmp = tempfile.mkdtemp(prefix="ms_gql_")

    def gql(self, query, mutacion=False, tag="q"):
        qf = os.path.join(self.tmp, tag + ".graphql")
        of = os.path.join(self.tmp, tag + ".json")
        io.open(qf, "w", encoding="utf-8").write(query)
        if os.path.exists(of):
            os.remove(of)
        cmd = [self.bin, "store", "execute", "-s", self.tienda,
               "--query-file", qf, "--json", "--output-file", of]
        if mutacion:
            cmd.append("--allow-mutations")
        r = subprocess.run(cmd, capture_output=True)
        if not os.path.exists(of):
            err = (r.stdout + r.stderr).decode("utf-8", "ignore")
            if "No stored app authentication" in err or "not authorized" in err.lower():
                sys.exit("La tienda no está autenticada. Corré (abre el navegador, esperá y autorizá):\n"
                         "  shopify store auth --store %s --scopes read_themes,write_themes,read_files,write_files,read_products"
                         % self.tienda)
            sys.exit("Falló la query %s:\n%s" % (tag, err[:800]))
        d = json.loads(io.open(of, encoding="utf-8-sig").read())
        if isinstance(d, dict) and d.get("errors"):
            sys.exit("Errores de la API: %s" % json.dumps(d["errors"])[:800])
        return d
