# -*- coding: utf-8 -*-
"""cobertura.py — mide si el sistema de trackeo por anuncio está funcionando: qué porcentaje de las ventas reales de los
últimos 8 días llegó acreditado a una campaña/anuncio de Meta, por fuente y en total.

Lee <dir>/ventas/normalizado.json (lo escribe ventas.py). Imprime una línea por fuente y el veredicto:
  TRACKEO OK (>= 85 %) · TRACKEO PARCIAL (30-85 %) · TRACKEO FALTA (< 30 %) · SIN DATOS (< 5 ventas en 8 d).
Escribe <dir>/cobertura.json.   Uso: python -X utf8 cobertura.py --dir <corrida> [--ok 85] [--falta 30] [--min-ventas 5]
"""
import os, sys, json, argparse, collections

def medir(filas):
    """filas de normalizado.json -> {fuente: (con_anuncio, total)} para el período 8d."""
    con = collections.Counter(); sin = collections.Counter(); prod = collections.Counter()
    for r in filas:
        if r.get("periodo") != "8d": continue
        f, nv, v = r.get("fuente"), r.get("nivel"), int(r.get("ventas") or 0)
        if nv == "campana": con[f] += v
        elif nv == "tienda": sin[f] += v          # ventas que llegaron sin campaña
        elif nv == "producto": prod[f] += v       # hotmart: total de ventas, con o sin sck
    out = {}
    for f in set(con) | set(sin) | set(prod):
        total = prod[f] if prod[f] else con[f] + sin[f]
        out[f] = (min(con[f], total), total)
    return out

def veredicto(con, total, ok=85, falta=30, min_ventas=5):
    if total < min_ventas: return "SIN DATOS", None
    pct = round(100 * con / total)
    return ("TRACKEO OK" if pct >= ok else "TRACKEO PARCIAL" if pct >= falta else "TRACKEO FALTA"), pct

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True)
    ap.add_argument("--ok", type=float, default=85); ap.add_argument("--falta", type=float, default=30)
    ap.add_argument("--min-ventas", type=int, default=5); A = ap.parse_args()
    ruta = os.path.join(A.dir, "ventas", "normalizado.json")
    if not os.path.exists(ruta): sys.exit("No existe ventas/normalizado.json: corré ventas.py antes.")
    filas = json.load(open(ruta, encoding="utf-8")).get("filas") or []
    por = medir(filas); res = {"fuentes": {}}
    for f, (c, t) in sorted(por.items()):
        v, pct = veredicto(c, t, A.ok, A.falta, A.min_ventas)
        res["fuentes"][f] = {"con_anuncio": c, "total": t, "pct": pct, "veredicto": v}
        print(f"  {f:12} {c:5d} de {t:5d} ventas con anuncio (8 d)  {'' if pct is None else str(pct) + ' %':>6}  {v}")
    C = sum(c for c, _ in por.values()); T = sum(t for _, t in por.values())
    v, pct = veredicto(C, T, A.ok, A.falta, A.min_ventas)
    res.update({"con_anuncio": C, "total": T, "pct": pct, "veredicto": v})
    tmp = os.path.join(A.dir, "cobertura.json.tmp")
    with open(tmp, "w", encoding="utf-8") as fh: json.dump(res, fh, ensure_ascii=False, indent=1)
    os.replace(tmp, os.path.join(A.dir, "cobertura.json"))
    print(f"{v}: {C} de {T} ventas de los últimos 8 días llegaron con su anuncio" + ("" if pct is None else f" ({pct} %)"))
    if v in ("TRACKEO FALTA", "SIN DATOS"): print("→ metodo/preparacion.md § 3: instalar o revisar el trackeo con kit/kit-atribucion-por-anuncio.md")
    elif v == "TRACKEO PARCIAL": print("→ decirlo en el informe y ofrecer completar la instalación (metodo/preparacion.md § 3)")
