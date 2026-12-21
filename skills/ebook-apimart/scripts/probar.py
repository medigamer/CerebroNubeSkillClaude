#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
probar.py — verifica que todo este en su lugar SIN generar ninguna imagen (gratis).

    python probar.py

Separa los dos fallos que se confunden entre si:
  · no hay salida a internet  -> firewall, proxy o VPN de la maquina
  · la clave no sirve         -> falta en ~/.claude/.env, esta mal copiada, o sin saldo
"""

import io
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("APIMART_BASE", "https://api.apimart.ai/v1")
HOST = BASE.split("//")[-1].split("/")[0]

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from generar import clave
except ImportError:
    def clave():
        return os.environ.get("APIMART_API_KEY")

fallos = []


def check(nombre, ok, detalle=""):
    print("  %s  %-30s %s" % ("OK " if ok else "!! ", nombre, detalle))
    if not ok:
        fallos.append(nombre)


print("\nebook-apimart — prueba (no gasta nada)\n")

check("python 3.8+", sys.version_info >= (3, 8), sys.version.split()[0])

try:
    import PIL
    check("Pillow", True, PIL.__version__ + "  (opcional)")
except ImportError:
    check("Pillow", True, "no esta; uso el escritor interno de PDF")

aqui = os.path.dirname(os.path.abspath(__file__))
for f in ("generar.py", "armar_pdf.py"):
    check(f, os.path.exists(os.path.join(aqui, f)))

# --- salida a internet
red = False
try:
    req = urllib.request.Request(BASE + "/tasks/prueba-de-red",
                                 headers={"Authorization": "Bearer x"})
    urllib.request.urlopen(req, timeout=25)
    red = True
except urllib.error.HTTPError as e:
    red = True  # contesto el servidor: la red esta abierta
    codigo = e.code
except Exception as e:  # noqa: BLE001 - cualquier fallo de red cuenta igual
    check("salida de red a " + HOST, False, str(e)[:60])
if red:
    check("salida de red a " + HOST, True)

# --- la clave
k = clave()
if not k:
    check("clave de APIMART", False,
          "falta la linea APIMART_API_KEY=... en ~/.claude/.env")
elif red:
    try:
        req = urllib.request.Request(BASE + "/tasks/no-existe-esta-tarea",
                                     headers={"Authorization": "Bearer " + k})
        urllib.request.urlopen(req, timeout=25)
        check("clave de APIMART", True, "...%s" % k[-4:])
    except urllib.error.HTTPError as e:
        # 401/403 = la clave no sirve. Cualquier otro codigo = la clave paso el
        # control y el error es solo que la tarea no existe, que es lo esperado.
        ok = e.code not in (401, 403)
        check("clave de APIMART", ok,
              ("...%s" % k[-4:]) if ok else "rechazada (HTTP %d)" % e.code)
    except Exception as e:  # noqa: BLE001
        check("clave de APIMART", False, str(e)[:60])
else:
    check("clave de APIMART", False, "no la pude probar: la red esta cerrada")

print("")
if fallos:
    print("Faltan: %s\n" % ", ".join(fallos))
    if any("red" in f for f in fallos):
        print("Si fallo la red: revisa firewall, proxy o VPN. La skill necesita")
        print("llegar a api.apimart.ai por HTTPS.\n")
    if any("clave" in f for f in fallos):
        print("La clave va en ~/.claude/.env, en una linea:")
        print("    APIMART_API_KEY=tu-key\n")
    sys.exit(1)
print("Todo listo. Pasame la landing y el PDF de referencia.\n")
