# -*- coding: utf-8 -*-
"""Saca el dominio permanente xxxx.myshopify.com de una tienda a partir de su dominio vanity.
El CLI de Shopify rechaza el vanity ("not authorized"); el permanente está en el HTML del storefront.

Uso: python dominio.py https://mitienda.com
"""
import re, sys, urllib.request

u = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
if not u.startswith("http"):
    u = "https://" + u
req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
found = sorted(set(re.findall(r"[a-zA-Z0-9-]+\.myshopify\.com", html)))
if not found:
    sys.exit("No encontré ningún *.myshopify.com en esa página. ¿Es una tienda Shopify?")
for f in found:
    print(f)
