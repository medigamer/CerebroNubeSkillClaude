# -*- coding: utf-8 -*-
"""tests/casos_cobertura.py — fija la medición del trackeo (scripts/cobertura.py) con ventas sintéticas.
  python -X utf8 tests/casos_cobertura.py   → "Todos los casos pasan" o la lista de los que fallan.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import cobertura as C

def f(fuente, nivel, ventas, periodo="8d"): return {"fuente": fuente, "nivel": nivel, "periodo": periodo, "ventas": ventas}
casos = []
def caso(n, ok): casos.append((n, ok)); print(("OK  " if ok else "FALLA ") + n)

# hotmart: el total sale de las filas por producto; con anuncio = filas de campaña
m = C.medir([f("hotmart", "producto", 20), f("hotmart", "campana", 12), f("hotmart", "campana", 6), f("hotmart", "anuncio", 18)])
caso("hotmart: 18 de 20 con anuncio", m["hotmart"] == (18, 20))
caso("hotmart 90 % = OK", C.veredicto(*m["hotmart"]) == ("TRACKEO OK", 90))
# tienda: sin campaña = filas de tienda
m = C.medir([f("impultienda", "campana", 5), f("impultienda", "tienda", 5), f("impultienda", "conjunto", 5)])
caso("impultienda: 5 de 10", m["impultienda"] == (5, 10))
caso("50 % = PARCIAL", C.veredicto(5, 10) == ("TRACKEO PARCIAL", 50))
m = C.medir([f("imc", "tienda", 9), f("imc", "campana", 1), f("imc", "tienda", 0)])
caso("10 % = FALTA", C.veredicto(*m["imc"]) == ("TRACKEO FALTA", 10))
caso("menos de 5 ventas = SIN DATOS", C.veredicto(3, 3) == ("SIN DATOS", None))
caso("otros períodos no cuentan", C.medir([f("csv", "campana", 7, "30d"), f("csv", "campana", 2)])["csv"] == (2, 2))
caso("borde 85 % = OK", C.veredicto(85, 100)[0] == "TRACKEO OK" and C.veredicto(84, 100)[0] == "TRACKEO PARCIAL")
caso("borde 30 % = PARCIAL", C.veredicto(30, 100)[0] == "TRACKEO PARCIAL" and C.veredicto(29, 100)[0] == "TRACKEO FALTA")

fallan = [n for n, ok in casos if not ok]
if fallan: print("\nFALLAN:", *fallan, sep="\n  "); sys.exit(1)
print(f"\nTodos los casos pasan ({len(casos)})")
