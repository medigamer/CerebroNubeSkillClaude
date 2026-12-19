# -*- coding: utf-8 -*-
"""ventas.py — normaliza las ventas REALES de cada fuente a un solo formato, para que cruce.py no sepa de pasarelas.

Uso:  python -X utf8 ventas.py --dir <carpeta de la corrida> [--config investigador-supremo.json] [--hoy YYYY-MM-DD]

Lee lo que haya en <dir>/ventas/ (cada fuente en su subcarpeta, ver metodo/fuentes.md) y escribe
<dir>/ventas/normalizado.json con filas:
  {fuente, nivel: campana|conjunto|anuncio|tienda, periodo: 8d|hoy|ayer|anteayer|30d, id, nombre, tienda, ventas, ingreso}
Ventanas (días de negocio, utc_offset de la config):
  8d = hoy y los 7 días anteriores (= last_7d + today del conector de Meta) · 30d = hoy y los 29 anteriores.
Fuentes: impultienda (MCP campanas_utm) · hotmart (hotmart_sck.mjs) ·
         imc (IsMyCheckout imc_orders) · csv (exportación manual de cualquier pasarela).
"""
import os, sys, json, glob, csv, argparse, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_norm as L

ap = argparse.ArgumentParser()
ap.add_argument("--dir", required=True); ap.add_argument("--config", default=None); ap.add_argument("--hoy", default=None)
A = ap.parse_args()
cfg = L.cargar_config(A.config)
HOY = A.hoy or L.dia_negocio(cfg)
AYER, ANTE = L.dias_antes(HOY, 1), L.dias_antes(HOY, 2)
D8, D30 = L.dias_antes(HOY, 7), L.dias_antes(HOY, 29)
VD = os.path.join(A.dir, "ventas")
F = cfg.get("fuentes") or {}
filas, fuentes, notas = [], [], []

def periodos_de(dia):
    """a qué ventanas pertenece un día"""
    p = []
    if D8 <= dia <= HOY: p.append("8d")
    if D30 <= dia <= HOY: p.append("30d")
    if dia == HOY: p.append("hoy")
    if dia == AYER: p.append("ayer")
    if dia == ANTE: p.append("anteayer")
    return p

def agregar(fuente, nivel, periodo, id_, nombre, tienda, ventas, ingreso):
    filas.append({"fuente": fuente, "nivel": nivel, "periodo": periodo, "id": str(id_ or ""), "nombre": nombre or "",
                  "tienda": tienda or "", "ventas": ventas, "ingreso": round(float(ingreso or 0), 2)})

def sumar_por_dia(fuente, eventos):
    """eventos: [{dia, campaign_id, adset_id, ad_id, campaign_name, tienda, ingreso}] -> filas agregadas por ventana"""
    acc = collections.defaultdict(lambda: [0, 0.0, ""])
    for e in eventos:
        for p in periodos_de(e["dia"]):
            for nivel, k in (("campana", "campaign_id"), ("conjunto", "adset_id"), ("anuncio", "ad_id")):
                if e.get(k):
                    a = acc[(nivel, p, str(e[k]))]; a[0] += 1; a[1] += e["ingreso"]; a[2] = e.get("campaign_name") or a[2]
            if not e.get("campaign_id") and e.get("tienda"):
                a = acc[("tienda", p, e["tienda"])]; a[0] += 1; a[1] += e["ingreso"]; a[2] = e["tienda"]
    for (nivel, p, id_), (v, i, n) in acc.items():
        agregar(fuente, nivel, p, id_, n, "", v, i)

# ---------- impultienda ----------
def impultienda():
    base = os.path.join(VD, "impultienda")
    if not os.path.isdir(base): return
    n_tiendas = 0
    for td in sorted(glob.glob(os.path.join(base, "*"))):
        if not os.path.isdir(td): continue
        store_id = os.path.basename(td); n_tiendas += 1
        nombre_tienda = store_id
        archivos = sorted(glob.glob(os.path.join(td, "*.json")))
        # Un mismo período puede venir en varios niveles (campana_hoy + conjunto_hoy): las filas de campaña y de tienda
        # se toman de UN solo archivo por período (campana > conjunto > anuncio), si no se cuentan dos veces.
        niveles_por_periodo = {}
        for f in archivos:
            nf = os.path.basename(f)[:-5]
            if "_" in nf: niveles_por_periodo.setdefault(nf.split("_", 1)[1], set()).add(nf.split("_", 1)[0])
        def primario(periodo):
            nv = niveles_por_periodo.get(periodo, set())
            return "campana" if "campana" in nv else ("conjunto" if "conjunto" in nv else "anuncio")
        def primario_conjunto(periodo):
            return "conjunto" if "conjunto" in niveles_por_periodo.get(periodo, set()) else "anuncio"
        for f in archivos:
            nombre_f = os.path.basename(f)[:-5]  # p.ej. anuncio_8d · campana_hoy · anuncio_30d
            if "_" not in nombre_f: continue
            nivel_f, periodo = nombre_f.split("_", 1)
            es_primario = nivel_f == primario(periodo); es_primario_conj = nivel_f == primario_conjunto(periodo)
            try: d = json.load(open(f, encoding="utf-8"))
            except Exception as e: notas.append(f"impultienda {store_id}/{nombre_f}: JSON ilegible ({e})"); continue
            d = d.get("structuredContent") or d
            utm = d.get("utm") or {}
            nombre_tienda = d.get("tienda") or nombre_tienda
            for r in utm.get("filas") or []:
                cid = L.last_id(r.get("utm_campaign")); aid = L.last_id(r.get("utm_medium")); adid = L.last_id(r.get("anuncio") or r.get("utm_content"))
                v, i = int(r.get("ventas") or 0), float(r.get("ingresos") or 0)
                if nivel_f == "anuncio" and adid: agregar("impultienda", "anuncio", periodo, adid, r.get("anuncio"), store_id, v, i)
                if es_primario_conj and nivel_f in ("anuncio", "conjunto") and aid: agregar("impultienda", "conjunto", periodo, aid, r.get("utm_medium"), store_id, v, i)
                if not es_primario: continue
                if cid: agregar("impultienda", "campana", periodo, cid, r.get("utm_campaign"), store_id, v, i)
                elif not aid and not adid: agregar("impultienda", "tienda", periodo, store_id, nombre_tienda, store_id, v, i)
            sin = utm.get("sin_utm") or {}
            if es_primario and sin.get("ventas"): agregar("impultienda", "tienda", periodo, store_id, nombre_tienda, store_id, int(sin["ventas"]), float(sin.get("ingresos") or 0))
            if utm.get("filas_omitidas"): notas.append(f"impultienda {store_id} {nombre_f}: {utm['filas_omitidas']} filas omitidas (subí limit)")
    if n_tiendas: fuentes.append(f"impultienda ({n_tiendas} tiendas)")

# ---------- hotmart ----------
def hotmart():
    f = os.path.join(VD, "hotmart", "ventas.json")
    if not os.path.exists(f): return
    d = json.load(open(f, encoding="utf-8")); ventas = d.get("ventas") or d
    sep = (F.get("hotmart") or {}).get("sck_separador", "hQwK21wXxR")
    modo_neto = (F.get("hotmart") or {}).get("neto", "productor+coproductor")
    off = float(cfg.get("utc_offset", -4)); ev = []; sin_sck = 0
    for v in ventas:
        if v.get("status") not in ("APPROVED", "COMPLETE"): continue
        dia = (datetime.datetime.fromtimestamp(v["fecha_ms"] / 1000, datetime.timezone.utc) + datetime.timedelta(hours=off)).strftime("%Y-%m-%d")
        if modo_neto == "bruto": ingreso = v.get("precio_usd") or v.get("precio") or 0
        elif modo_neto == "productor": ingreso = v.get("neto_prod") if v.get("neto_prod") is not None else v.get("neto")
        else: ingreso = v.get("neto")
        p = (v.get("sck") or "").split(sep)
        def parte(i):
            if len(p) <= i or "|" not in p[i]: return ("", "")
            n, id_ = p[i].rsplit("|", 1); return n.strip(), id_.strip()
        cn, cid = parte(1); an, aid = parte(2); dn, adid = parte(3)
        if not cid: sin_sck += 1
        ev.append({"dia": dia, "campaign_id": cid, "adset_id": aid, "ad_id": adid, "campaign_name": cn, "tienda": "", "ingreso": float(ingreso or 0),
                   "producto": str(v.get("product_id") or "")})
    sumar_por_dia("hotmart", ev)
    fuentes.append(f"hotmart ({len(ev)} ventas aprobadas, neto={modo_neto})")
    if sin_sck: notas.append(f"hotmart: {sin_sck} ventas sin sck (no se acreditan a ningún anuncio; se cuentan en el total por producto)")
    # total por producto (sin atribución) para el cruce por producto × mercado
    por_prod = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
    for e in ev:
        for per in periodos_de(e["dia"]): a = por_prod[e["producto"]][per]; a[0] += 1; a[1] += e["ingreso"]
    for prod, pers in por_prod.items():
        for per, (v, i) in pers.items(): agregar("hotmart", "producto", per, prod, prod, "", v, i)

# ---------- IsMyCheckout ----------
def imc():
    base = os.path.join(VD, "imc")
    if not os.path.isdir(base): return
    off = float(cfg.get("utc_offset", -4)); ev = []; n = 0
    for td in sorted(glob.glob(os.path.join(base, "*"))):
        if not os.path.isdir(td): continue
        slug = os.path.basename(td); f = os.path.join(td, "orders.json")
        if not os.path.exists(f): continue
        d = json.load(open(f, encoding="utf-8")); d = d.get("structuredContent") or d
        ords = d.get("ordenes") if isinstance(d, dict) else d
        n += 1
        for o in ords or []:
            if o.get("estado") not in ("pagado", "paid", "approved"): continue
            if o.get("parent_order"): continue   # upsell: suma ingreso, no venta → se ignora para no inflar ventas; ingreso entra abajo
            ts = o.get("created_at"); dia = (datetime.datetime.fromtimestamp(float(ts), datetime.timezone.utc) + datetime.timedelta(hours=off)).strftime("%Y-%m-%d") if ts else HOY
            total = float(o.get("total") or 0) * L.FX.get((o.get("moneda") or "USD").upper(), 1.0)
            ev.append({"dia": dia, "campaign_id": L.last_id(o.get("utm_campaign")), "adset_id": L.last_id(o.get("utm_medium") or o.get("utm_term")),
                       "ad_id": L.last_id(o.get("utm_content")), "campaign_name": o.get("utm_campaign") or "", "tienda": slug, "ingreso": total})
        for o in ords or []:   # upsells post-compra: ingreso al padre, sin contar venta
            if o.get("estado") in ("pagado", "paid", "approved") and o.get("parent_order"):
                ts = o.get("created_at"); dia = (datetime.datetime.fromtimestamp(float(ts), datetime.timezone.utc) + datetime.timedelta(hours=off)).strftime("%Y-%m-%d") if ts else HOY
                for p in periodos_de(dia): agregar("imc", "tienda", p, slug, slug, slug, 0, float(o.get("total") or 0) * L.FX.get((o.get("moneda") or "USD").upper(), 1.0))
    sumar_por_dia("imc", ev)
    if n: fuentes.append(f"ismycheckout ({n} tiendas, {len(ev)} órdenes pagas)")

# ---------- CSV genérico ----------
def csv_generico():
    base = os.path.join(VD, "csv")
    if not os.path.isdir(base): return
    ev = []
    for f in sorted(glob.glob(os.path.join(base, "*.csv"))):
        with open(f, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                ev.append({"dia": (r.get("dia") or r.get("fecha") or "")[:10], "campaign_id": r.get("campaign_id") or "", "adset_id": r.get("adset_id") or "",
                           "ad_id": r.get("ad_id") or "", "campaign_name": r.get("campaign_name") or "", "tienda": r.get("tienda") or "",
                           "ingreso": L.num(r.get("ingreso") or r.get("ingreso_usd") or r.get("valor"))})
    if ev: sumar_por_dia("csv", ev)
    if ev: fuentes.append(f"csv ({len(ev)} ventas)")

impultienda(); hotmart(); imc(); csv_generico()
if not fuentes: notas.append("SIN FUENTE DE VENTAS REALES: el cruce va a usar solo el píxel de Meta (menos confiable)")
L.escribir_json(os.path.join(VD, "normalizado.json"), {"hoy": HOY, "ventanas": {"8d": [D8, HOY], "30d": [D30, HOY]}, "fuentes": fuentes, "notas": notas, "filas": filas})
tot = collections.defaultdict(lambda: [0, 0.0])
for r in filas:
    if r["periodo"] == "8d" and r["nivel"] in ("campana", "tienda", "producto"): t = tot[(r["fuente"], r["nivel"])]; t[0] += r["ventas"]; t[1] += r["ingreso"]
print("hoy", HOY, "| fuentes:", "; ".join(fuentes) or "ninguna")
for (fu, nv), (v, i) in sorted(tot.items()): print(f"  {fu:12} {nv:9} 8d: {v:5d} ventas  USD {i:9.2f}")
for n in notas: print("  nota:", n)
