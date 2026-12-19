# -*- coding: utf-8 -*-
"""cruce.py — cruza el gasto de Meta con las ventas REALES y aplica las reglas del método (metodo/investigacion.md).

Uso:  python -X utf8 cruce.py --dir <carpeta de la corrida> [--config investigador-supremo.json] [--hoy YYYY-MM-DD]
                          [--estado investigador-estado.json] [--guardar-estado] [modo] [filtro]
Modos de impresión: resumen (default) · camp · prod · adset [texto en el nombre de la campaña] · madres · cbo
Escribe <dir>/cruce.json (todas las filas) y <dir>/propuesta.json (lo que el informe tiene que decir).
Nunca toca Meta: solo lee los volcados y propone.
"""
import os, sys, json, argparse, collections, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_norm as L

ap = argparse.ArgumentParser()
ap.add_argument("--dir", required=True); ap.add_argument("--config", default=None); ap.add_argument("--hoy", default=None)
ap.add_argument("--estado", default="investigador-estado.json"); ap.add_argument("--guardar-estado", action="store_true")
ap.add_argument("modo", nargs="?", default="resumen"); ap.add_argument("filtro", nargs="?", default="")
A = ap.parse_args()
cfg = L.cargar_config(A.config); U = cfg["umbrales"]
M = L.load_meta(cfg, A.dir)
V = L.ventas_norm(A.dir)
HOY = A.hoy or V.get("hoy") or L.dia_negocio(cfg)
AYER, ANTE = L.dias_antes(HOY, 1), L.dias_antes(HOY, 2)
AHORA = datetime.datetime.now(datetime.timezone.utc)
ESTADO = json.load(open(A.estado, encoding="utf-8")) if os.path.exists(A.estado) else {"observaciones": {}, "madres": {}}
ESTADO.setdefault("observaciones", {}); ESTADO.setdefault("madres", {})
PRIORIDAD = (cfg.get("fuentes") or {}).get("prioridad") or ["hotmart", "impultienda", "imc", "csv"]
TIENDAS_CAMP = {str(k): str(v) for k, v in ((cfg.get("fuentes") or {}).get("tiendas_campana") or {}).items()}
PRECIOS = (cfg.get("productos") or {}).get("precios") or {}
if not M: raise SystemExit(f"No hay volcados de Meta en {A.dir}/meta: corré meta_armar.py primero")

def r(x, y): return (x / y) if y else 0.0

# ---------- ventas reales: índice (fuente, nivel, periodo, id) ----------
IDX = collections.defaultdict(lambda: [0, 0.0])
FUENTES_DE = collections.defaultdict(set)      # (nivel, id) -> fuentes con datos
DIARIO_CONJ = set()                             # fuentes que traen hoy/ayer/anteayer a nivel conjunto
for row in V.get("filas", []):
    k = (row["fuente"], row["nivel"], row["periodo"], row["id"]); IDX[k][0] += row["ventas"]; IDX[k][1] += row["ingreso"]
    FUENTES_DE[(row["nivel"], row["id"])].add(row["fuente"])
    if row["nivel"] == "conjunto" and row["periodo"] in ("hoy", "ayer", "anteayer"): DIARIO_CONJ.add(row["fuente"])

def fuente_de(nivel, id_):
    fs = FUENTES_DE.get((nivel, id_)) or set()
    for p in PRIORIDAD:
        if p in fs: return p
    return next(iter(fs), None)

def real(nivel, periodo, id_):
    """(ventas, ingreso, fuente) reales de una entidad en una ventana, de UNA sola fuente (la prioritaria que la tenga)."""
    f = fuente_de(nivel, id_)
    if not f: return 0, 0.0, "-"
    v, i = IDX.get((f, nivel, periodo, id_), [0, 0.0]); return v, i, f

def tiendas_de_campana(cid, nombre):
    n = L.norm(nombre)
    return [t for t, dest in TIENDAS_CAMP.items() if dest == cid or (not dest.isdigit() and L.norm(dest) in n)]

def real_tienda(periodo, tienda):
    for p in PRIORIDAD:
        if (p, "tienda", periodo, tienda) in IDX: return IDX[(p, "tienda", periodo, tienda)]
    return [0, 0.0]

# ---------- métricas secundarias ----------
def bandas(m):
    """(catastrófico, n_flojas, detalle)"""
    cat, flojas, det = False, 0, []
    if m.get("imp", 0) >= 300 and m.get("ctr", 0) == 0: cat = True; det.append("CTR 0")
    if m.get("clics", 0) >= 3 and m.get("cpc", 0) >= U["cpc_roto"]: cat = True; det.append(f"CPC {m['cpc']:.2f} roto")
    if m.get("cpm", 0) >= U["cpm_catastrofico"]: cat = True; det.append(f"CPM {m['cpm']:.0f}")
    if m.get("imp", 0) >= 200 and 0 < m.get("ctr", 0) < U["ctr_min"]: flojas += 1; det.append(f"CTR {m['ctr']:.2f}")
    if U["cpc_max"] <= m.get("cpc", 0) < U["cpc_roto"]: flojas += 1; det.append(f"CPC {m['cpc']:.2f}")
    if U["cpm_catastrofico"] / 2 <= m.get("cpm", 0) < U["cpm_catastrofico"]: flojas += 1; det.append(f"CPM {m['cpm']:.0f}")
    if m.get("lpv", 0) >= 15 and r(m.get("ic", 0), m.get("lpv", 0)) < U["ic_lpv_min"]: flojas += 1; det.append(f"IC/LPV {100*r(m.get('ic',0), m.get('lpv',0)):.0f}%")
    return cat, flojas, ", ".join(det)

def feas(m):
    cat, flojas, det = bandas(m); return (cat or flojas >= 2), det

def edad_dias(e):
    d = e.get("start") or e.get("created")
    if not d or d > HOY: return 0
    return (datetime.date.fromisoformat(HOY) - datetime.date.fromisoformat(d)).days + 1

def horas_vida(e):
    s = e.get("start_full") or e.get("created_full")
    if not s: return 0.0
    try:
        t = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
        if t.tzinfo is None: t = t.replace(tzinfo=datetime.timezone.utc)
        return max(0.0, (AHORA - t).total_seconds() / 3600)
    except Exception: return 0.0

# ---------- serie diaria por conjunto (gasto / compras píxel) ----------
daily = collections.defaultdict(dict); adset_camp = {}
for a in M.values():
    for e in a["adsets_daily"]:
        if e["date_start"]: daily[e["id"]][e["date_start"]] = e
    for s in a["adsets"].get("maximum", []): adset_camp[s["id"]] = s["campaign_id"]
def gasto_dia_campana(cid, dia):
    return sum(d.get(dia, {}).get("gasto", 0) for sid, d in daily.items() if adset_camp.get(sid) == cid)

# ---------- campañas ----------
rows_c = []; by_cid = {}
for aid, a in M.items():
    W = {w: {c["id"]: c for c in a["campaigns"].get(w, [])} for w in L.VENTANAS}
    for c in W["maximum"].values():
        if c["status"] != "ACTIVE": continue
        i = c["id"]; g7 = W["last_7d"].get(i, {}).get("gasto", 0); gh = W["today"].get(i, {}).get("gasto", 0); ga = W["yesterday"].get(i, {}).get("gasto", 0)
        g3 = W["last_3d"].get(i, {}).get("gasto", 0); gaa = gasto_dia_campana(i, ANTE)
        px8 = W["last_7d"].get(i, {}).get("px_v", 0) + W["today"].get(i, {}).get("px_v", 0)
        v8, i8, src = real("campana", "8d", i); vh, ih, _ = real("campana", "hoy", i); va, ia, _ = real("campana", "ayer", i); vaa, iaa, _ = real("campana", "anteayer", i)
        v30, i30, _ = real("campana", "30d", i)
        for t in tiendas_de_campana(i, c["name"]):
            x8, xh, xa, xaa, x30 = (real_tienda(p, t) for p in ("8d", "hoy", "ayer", "anteayer", "30d"))
            v8 += x8[0]; i8 += x8[1]; vh += xh[0]; ih += xh[1]; va += xa[0]; ia += xa[1]; vaa += xaa[0]; iaa += xaa[1]; v30 += x30[0]; i30 += x30[1]
            if x8[0] or x8[1] or x30[0]: src = (src + "+tienda") if src != "-" else "tienda"
        m7 = W["last_7d"].get(i) if W["last_7d"].get(i, {}).get("gasto", 0) > 0 else (W["today"].get(i) or {})   # la fila vacía de last_7d no tapa la de hoy
        row = {"acc": a["name"], "acc_id": aid, "id": i, "name": c["name"], "created": c["created"], "start": c["start"], "edad": edad_dias(c), "horas": horas_vida(c),
               "bud": c["daily_budget"], "cbo": c["daily_budget"] is not None and c["daily_budget"] > 0, "madre": L.es_madre(c["name"], cfg), "key": L.key(c["name"], cfg),
               "g8": g7 + gh, "g7": g7, "g3": g3, "ga": ga, "gaa": gaa, "gh": gh, "gvida": c["gasto"], "px8": px8, "pxvida": c["px_v"],
               "v8": v8, "i8": i8, "roas": r(i8, g7 + gh), "vh": vh, "ih": ih, "va": va, "ia": ia, "vaa": vaa, "iaa": iaa, "v30": v30, "i30": i30,
               "roas_h": r(ih, gh), "roas_a": r(ia, ga), "roas_3d": r(ih + ia + iaa, gh + ga + gaa), "src": src,
               "cpm": m7.get("cpm", 0), "ctr": m7.get("ctr", 0), "cpc": m7.get("cpc", 0), "lpv": m7.get("lpv", 0), "ic": m7.get("ic", 0), "imp": m7.get("imp", 0), "clics": m7.get("clics", 0),
               "pixel_cero": (px8 == 0 and v8 > 0), "conjuntos_activos": 0}
        rows_c.append(row); by_cid[i] = row

# ---------- conjuntos ----------
rows_a = []
for aid, a in M.items():
    W = {w: {s["id"]: s for s in a["adsets"].get(w, [])} for w in L.VENTANAS}
    for s in W["maximum"].values():
        if s["status"] != "ACTIVE" or s["campaign_id"] not in by_cid: continue
        c = by_cid[s["campaign_id"]]; c["conjuntos_activos"] += 1
        if c["madre"]: continue
        i = s["id"]; s7 = W["last_7d"].get(i, {}); sh = W["today"].get(i, {}); sa = W["yesterday"].get(i, {}); s3 = W["last_3d"].get(i, {})
        g7 = s7.get("gasto", 0); gh = sh.get("gasto", 0)
        v8, i8, src = real("conjunto", "8d", i)
        dd = daily[i]; serie = [(k, dd[k]["gasto"], dd[k]["px_v"]) for k in sorted(dd) if k >= L.dias_antes(HOY, 7)] + [(HOY, gh, sh.get("px_v", 0))]
        serie3 = " ".join(f"{k[5:]}:{g:.0f}/{p:.0f}" for k, g, p in serie[-3:])
        m = s7 if g7 > 0 else sh
        rows_a.append({"acc": a["name"], "acc_id": aid, "id": i, "name": s["name"], "camp": c["name"], "camp_id": c["id"], "key": c["key"], "cbo": c["cbo"], "created": s["created"], "start": s["start"],
                       "edad": edad_dias(s), "bud": s["daily_budget"], "surf": bool(s["daily_budget"] and s["daily_budget"] > U["presupuesto_base"] * 1.05),
                       "g8": g7 + gh, "g7": g7, "g3": s3.get("gasto", 0), "ga": sa.get("gasto", 0), "gh": gh, "gvida": s["gasto"],
                       "px8": s7.get("px_v", 0) + sh.get("px_v", 0), "pxvida": s["px_v"], "pxh": sh.get("px_v", 0),
                       "v8": v8, "i8": i8, "roas": r(i8, g7 + gh), "src": src,
                       "cpm": m.get("cpm", 0), "ctr": m.get("ctr", 0), "cpc": m.get("cpc", 0), "lpv": m.get("lpv", 0), "ic": m.get("ic", 0), "imp": m.get("imp", 0), "clics": m.get("clics", 0),
                       "serie": serie, "serie_txt": " ".join(f"{k[5:]}:{g:.0f}/{p:.0f}" for k, g, p in serie), "serie3": serie3})

# ---------- producto × mercado ----------
prod = collections.defaultdict(lambda: collections.defaultdict(float))
for c in rows_c:
    p = prod[c["key"]]
    for k in ("g8", "i8", "v8", "gh", "ih", "ga", "ia", "gaa", "iaa"): p[k] += c[k]
    p["n"] += 1; p["edad"] = max(p["edad"], c["edad"]); p["madres"] += 1 if c["madre"] else 0
for s in rows_a:   # «a base» = conjuntos ABO sin surf
    if not s["surf"] and not s["cbo"]: p = prod[s["key"]]; p["gb"] += s["g8"]; p["ib"] += s["i8"]
rows_p = []
for k, p in prod.items():
    roas = r(p["i8"], p["g8"]); base3 = r(p["ih"] + p["ia"] + p["iaa"], p["gh"] + p["ga"] + p["gaa"]); roas_base = r(p["ib"], p["gb"]) if p["gb"] >= 20 else roas
    if p["edad"] < U["dia_juicio"] or p["g8"] < 30: ver = f"día {int(p['edad'])} · sin veredicto"
    elif roas <= U["roas_descartar"]:
        if roas_base <= U["roas_descartar"] and base3 < U["roas_descartar"]: ver = "DESCARTAR"
        elif base3 >= U["roas_mantener"] or roas_base >= U["roas_mantener"]: ver = "BASE SOLA (lo hunde el surf / una pre-escala)"
        else: ver = "EN EL CORTE: base sola; si mañana sigue ≤ 1,5, descartar"
    elif roas < U["roas_mantener"]: ver = "BASE SOLA, sin renovar"
    else: ver = "OK"
    rows_p.append({"key": k, "n": int(p["n"]), "madres": int(p["madres"]), "edad": int(p["edad"]), "g8": p["g8"], "v8": int(p["v8"]), "i8": p["i8"], "roas": roas, "base3": base3, "roas_base": roas_base,
                   "roas_h": r(p["ih"], p["gh"]), "roas_a": r(p["ia"], p["ga"]), "veredicto": ver})
prod_ver = {p["key"]: p["veredicto"] for p in rows_p}
# la «base» de cada producto: su mejor conjunto ABO vivo por ROAS real (con ≥ 2 ventas)
base_de = {}
for s in rows_a:
    if s["cbo"] or s["v8"] < 2: continue
    if s["key"] not in base_de or s["roas"] > base_de[s["key"]]["roas"]: base_de[s["key"]] = s

# ---------- racha de ceros ----------
# píxel subcontando por campaña: algún día reciente con ventas reales y 0 compras de píxel en todos sus conjuntos
px_dia_camp = collections.defaultdict(lambda: collections.defaultdict(float))
for s in rows_a:
    for k, g, p in s["serie"]: px_dia_camp[s["camp_id"]][k] += p
PX_SUBCUENTA = {c["id"] for c in rows_c if any(v > 0 and px_dia_camp[c["id"]].get(d, 0) == 0 for d, v in ((HOY, c["vh"]), (AYER, c["va"]), (ANTE, c["vaa"])))}

def dias_cero(s, c):
    """(n días consecutivos sin venta contando desde hoy, modo). modo: 'real' (ventas diarias del conjunto), 'campana' (la campaña tiene un solo
    conjunto: valen sus ventas diarias), 'px' (píxel, hay que confirmar en la tienda antes de apagar), None (no evaluable)."""
    f = s["src"]
    if f in DIARIO_CONJ:
        gpd = {k: g for k, g, _ in s["serie"]}
        dias = [(d, gpd.get(d, 0), IDX.get((f, "conjunto", per, s["id"]), [0, 0])[0]) for d, per in ((HOY, "hoy"), (AYER, "ayer"), (ANTE, "anteayer"))]; modo = "real"
    elif c["conjuntos_activos"] == 1 and (c["vh"] + c["va"] + c["vaa"] > 0 or c["pixel_cero"]):
        dias = [(HOY, c["gh"], c["vh"]), (AYER, c["ga"], c["va"]), (ANTE, c["gaa"], c["vaa"])]; modo = "campana"
    elif (s["px8"] == 0 and s["v8"] > 0) or c["id"] in PX_SUBCUENTA:
        return 0, None
    else:
        por = {k: (g, p) for k, g, p in s["serie"]}
        dias = [(d,) + por.get(d, (0, 0)) for d in (HOY, AYER, ANTE)]; modo = "px"
    n = 0
    for d, g, v in dias:
        if v > 0: break
        if g <= 0 or (d == HOY and g < U["gasto_min_hoy"]): continue   # hoy recién empezado (o un día sin entrega) no cuenta ni a favor ni en contra
        n += 1
    return n, modo

# ---------- reglas por conjunto ----------
for s in rows_a:
    c = by_cid[s["camp_id"]]; est, razon = None, ""
    fea, det = feas(s); ceros, modo_racha = dias_cero(s, c); eval_racha = modo_racha is not None
    px_tag = " [racha leída por píxel: confirmar en la tienda antes de apagar]" if modo_racha == "px" else ""
    tiene_ventas = s["v8"] > 0 or (s["src"] == "-" and s["px8"] > 0)   # sin fuente real: vale el píxel
    es_base = base_de.get(s["key"], {}).get("id") == s["id"]
    obs = ESTADO["observaciones"].get(s["id"])
    obs_txt = f" · 2 días sin venta (leído por {modo_racha}), métricas sanas: un día más"
    if s["g8"] <= 0:
        est, razon = "SIN ENTREGA", f"0 gasto en 8 días (USD {s['gvida']:.2f} de vida): no decide nada, revisar por qué no entrega"
    elif s["cbo"]:
        est, razon = "CBO", "se juzga la campaña (ver bloque CBO)"
    elif obs and obs.get("sentencia", HOY) <= HOY and eval_racha and ceros >= 1:
        est, razon = "OFF", f"en observación desde {obs.get('desde', '?')}: hoy sin venta, sentencia cumplida" + px_tag
    elif prod_ver.get(s["key"]) == "DESCARTAR":
        est, razon = "OFF", f"producto × mercado a descartar (7 d {prod[s['key']]['i8'] / max(prod[s['key']]['g8'], 1e-9):.2f}, base 3 d {r(prod[s['key']]['ih'] + prod[s['key']]['ia'] + prod[s['key']]['iaa'], prod[s['key']]['gh'] + prod[s['key']]['ga'] + prod[s['key']]['gaa']):.2f})"
    elif eval_racha and ceros >= 3:
        est, razon = "OFF", f"3 días sin venta ({s['serie3']}; leído por {modo_racha})" + px_tag
    elif eval_racha and ceros == 2 and fea:
        est, razon = "OFF", f"2 días sin venta (leído por {modo_racha}) y métricas feas ({det})" + px_tag
    elif eval_racha and ceros == 2 and tiene_ventas and s["roas"] < 1.0 and s["g8"] >= 15 and s["src"] != "-":
        est, razon = "OFF", f"2 días sin venta y ROAS real {s['roas']:.2f} < 1 (USD {s['g8']:.0f})" + px_tag
    elif tiene_ventas and s["edad"] >= U["dia_juicio"] and s["g8"] >= U["piso_gasto"]:
        if s["surf"]:
            if s["roas"] < U["roas_descartar"] and c["roas_3d"] < U["roas_mantener"] and (c["gh"] + c["ga"] + c["gaa"]) >= 3 * U["piso_gasto"]:
                est, razon = "OFF", f"surfeado (bud {s['bud']:.0f}) a {s['roas']:.2f} y la campaña a base 3 d da {c['roas_3d']:.2f}"
            else:
                est, razon = ("OBSERVACIÓN" if ceros == 2 else "SURF"), f"surfeado (bud {s['bud']:.0f}): ROAS amplio {s['roas']:.2f} no ejecuta; campaña 3 d {c['roas_3d']:.2f}"
        elif s["src"] == "-":
            est, razon = ("OBSERVACIÓN" if ceros == 2 else "NO DECIDIBLE"), f"sin fuente real: píxel {s['px8']:.0f} compras en 8 d; el ROAS del píxel no ejecuta"
        elif s["roas"] < U["roas_descartar"]:
            est, razon = "OFF", f"ROAS real 7 d {s['roas']:.2f} < {U['roas_descartar']} (día {s['edad']})"
        elif s["roas"] < U["roas_mantener"]:
            if es_base: est, razon = ("OBSERVACIÓN" if ceros == 2 else "BASE"), f"ROAS real 7 d {s['roas']:.2f}: es la base del producto, se queda sin renovar"
            else: est, razon = "OFF", f"ROAS real 7 d {s['roas']:.2f} < {U['roas_mantener']} (día {s['edad']}) y no es la base del producto"
        else:
            est, razon = ("OBSERVACIÓN" if ceros == 2 else "MANTENER"), f"ROAS real 7 d {s['roas']:.2f}" + (obs_txt if ceros == 2 else "")
    elif not tiene_ventas:
        cat, flojas, det2 = bandas(s)
        precio = PRECIOS.get(s["key"].split(":")[0]); techo = precio * U["techo_sin_venta_pct_precio"] if precio else None
        if cat: est, razon = "OFF", f"sin venta, catastrófico: {det2}"
        elif s["gvida"] < U["piso_gasto"]: est, razon = "ESPERAR", f"no llegó al piso (USD {s['gvida']:.2f})"
        elif flojas >= 2: est, razon = "OFF", f"sin venta a USD {s['gvida']:.2f}, dos flojas: {det2}"
        elif techo and s["gvida"] >= techo: est, razon = "OFF", f"sin venta, llegó al techo del 50 % del precio (USD {techo:.0f})"
        elif s["edad"] >= U["dia_juicio"] and s["gvida"] >= 2 * U["piso_gasto"]: est, razon = "OFF", f"día {s['edad']} sin vender nunca (USD {s['gvida']:.2f})"
        else:
            prox = next((x for x in (4, 5, 6, 8, 10, 14) if x > s["gvida"]), s["gvida"] + 2)
            if techo: prox = min(prox, techo)
            est, razon = f"TRAMO hasta ${prox:.0f}", f"sin venta, métricas {'sanas' if flojas == 0 else 'una floja: ' + det2}"
    else:
        est, razon = ("OBSERVACIÓN" if ceros == 2 else "MANTENER"), f"día {s['edad']}, vende (ROAS {s['roas']:.2f})" + (obs_txt if ceros == 2 else "")
    s["estado"], s["razon"], s["ceros"], s["feas"], s["es_base"], s["racha_modo"] = est, razon, ceros, det, es_base, modo_racha
    s["confirmar"] = (est == "OFF" and modo_racha == "px" and razon.startswith(("3 días", "2 días", "en observación")))

# ---------- CBO (no madre): se juzga la campaña ----------
rows_cbo = []
for c in rows_c:
    if not c["cbo"] or c["madre"]: continue
    fea, det = feas(c); est, razon = "MANTENER", ""
    if c["edad"] >= 2 and c["g8"] >= 50 and c["roas"] < U["roas_descartar"] and c["src"] != "-":
        est, razon = "APAGAR", f"CBO a USD {c['bud']:.0f}/día con ROAS real {c['roas']:.2f} (día {c['edad']}, hoy {c['roas_h']:.2f})"
    elif c["edad"] >= U["dia_juicio"] and c["roas"] < U["roas_mantener"] and c["src"] != "-":
        est, razon = "APAGAR", f"CBO a USD {c['bud']:.0f}/día: ROAS real 7 d {c['roas']:.2f} < {U['roas_mantener']} (día {c['edad']})"
    elif c["edad"] <= 1 and c["v8"] == 0 and fea and c["g8"] >= 10: est, razon = "APAGAR", f"día 1 sin venta con métricas feas ({det})"
    elif c["v8"] == 0: est, razon = "TRAMO", f"día {c['edad']} sin venta (USD {c['g8']:.0f}); métricas {'feas: ' + det if fea else 'sanas'}"
    else: razon = f"ROAS real 7 d {c['roas']:.2f}, hoy {c['roas_h']:.2f}"
    c["estado_cbo"] = est; rows_cbo.append({**c, "estado": est, "razon": razon})

# ---------- campañas vacías (un conjunto SIN ENTREGA no la mantiene viva) ----------
off_por_camp = collections.Counter(s["camp_id"] for s in rows_a if s["estado"] == "OFF")
sin_entrega_camp = collections.Counter(s["camp_id"] for s in rows_a if s["estado"] == "SIN ENTREGA")
apagar_camp = []
for c in rows_c:
    if c["madre"]: continue
    if c.get("estado_cbo") == "APAGAR": apagar_camp.append({**c, "razon": next(x["razon"] for x in rows_cbo if x["id"] == c["id"])})
    elif c["conjuntos_activos"] == 0: apagar_camp.append({**c, "razon": "sin conjuntos activos"})
    elif not c["cbo"] and off_por_camp.get(c["id"], 0) >= 1 and off_por_camp.get(c["id"], 0) + sin_entrega_camp.get(c["id"], 0) >= c["conjuntos_activos"]:
        extra = f" (+{sin_entrega_camp[c['id']]} sin entrega)" if sin_entrega_camp.get(c["id"]) else ""
        apagar_camp.append({**c, "razon": "queda vacía al apagar sus conjuntos" + extra})

# ---------- madres ----------
rows_m = []; sanidad_madres_px = False
for c in rows_c:
    if not c["madre"]: continue
    a = M[c["acc_id"]]; h = c["horas"]; fea, det = feas(c)
    if c["edad"] > 8 and c["i30"] > 0: g_vida, i_vida = c["gvida"], c["i30"]
    else: g_vida, i_vida = c["g8"], c["i8"]
    # 0 ventas reales es una lectura real si hay fuentes volcadas; es NO DECIDIBLE solo sin fuentes, o si el píxel ve ventas que ninguna fuente trae
    if not V.get("fuentes"): roas_vida = None
    elif c["src"] == "-" and c["px8"] > 0: roas_vida = None
    else: roas_vida = r(i_vida, g_vida)
    sost = c["roas_3d"]; mem = ESTADO["madres"].get(c["id"], {}); bajada = mem.get("bajada_en")
    ads = a["madre_ads"].get("maximum") or a["madre_ads"].get("last_7d") or []
    ads_c = [x for x in ads if x["campaign_id"] == c["id"]]
    adset_ids = {x["adset_id"] for x in ads_c if x["adset_id"]}
    v_conj = sum(real("conjunto", "30d", sid)[0] for sid in adset_ids) or c["v30"] or c["pxvida"] or c["v8"]
    if not (sum(real("conjunto", "30d", sid)[0] for sid in adset_ids) or c["v30"]): sanidad_madres_px = True
    if roas_vida is None: est, razon = "NO DECIDIBLE", ("sin fuente de ventas reales volcada" if not V.get("fuentes") else f"el píxel marca {c['px8']:.0f} compras y ninguna fuente trae ventas: ¿UTM/sck rotos o tienda sin volcar?")
    elif h < U["madre_horas"]:
        if g_vida >= 10 and roas_vida < U["madre_corte_temprano"] and fea: est, razon = "APAGAR (corte temprano)", f"< 48 h, ROAS {roas_vida:.2f} y métricas feas ({det})"
        else: est, razon = "NO TOCAR", f"{h:.0f} h de vida (< {U['madre_horas']}): ROAS {roas_vida:.2f}, " + (f"métricas feas ({det}) pero ROAS ≥ {U['madre_corte_temprano']}" if fea else "métricas aceptables")
    elif bajada:
        hb = (AHORA - datetime.datetime.fromisoformat(bajada)).total_seconds() / 3600
        if hb < U["madre_horas"]: est, razon = "ESPERAR", f"bajada hace {hb:.0f} h; releer a las 48 h (≤ 1,5 apagar · ≥ 1,9 sigue)"
        elif sost <= U["roas_descartar"]: est, razon = "APAGAR", f"48 h después de bajar: ROAS 3 d {sost:.2f} ≤ 1,5"
        elif sost >= U["roas_mantener"]: est, razon = "SIGUE (limpiar la bajada con estado.py limpiar)", f"48 h después de bajar: ROAS 3 d {sost:.2f} ≥ 1,9"
        else: est, razon = "ZONA GRIS", f"48 h después de bajar: ROAS 3 d {sost:.2f}, entre 1,5 y 1,9"
    elif sost >= U["madre_roas_sube"] and c["roas_h"] >= U["madre_roas_sube"] and c["roas_h"] >= c["roas_a"] and c["gh"] >= 5:
        est, razon = "SUBIR 30 %", f"3 d {sost:.2f} ≥ 2, hoy {c['roas_h']:.2f} ≥ ayer {c['roas_a']:.2f} → bud {c['bud'] or 0:.0f} → {(c['bud'] or 0) * U['madre_sube']:.0f}"
    elif sost >= U["madre_roas_sube"]: est, razon = "MANTENER", f"3 d {sost:.2f} ≥ 2 pero hoy {c['roas_h']:.2f} cae contra ayer {c['roas_a']:.2f} (o todavía sin gasto hoy)"
    else: est, razon = "BAJAR 30 %", f"3 d {sost:.2f} < 2 → bud {c['bud'] or 0:.0f} → {(c['bud'] or 0) * U['madre_baja']:.1f}; anotar con estado.py madre-bajada y releer a las 48 h"
    poda, poda_nota = [], ""
    if ads_c:
        g_tot = sum(x["gasto"] for x in ads_c) or 1e-9
        for x in sorted(ads_c, key=lambda x: -x["gasto"]):
            share = x["gasto"] / g_tot; v_ad = real("anuncio", "30d", x["id"])[0] or real("anuncio", "8d", x["id"])[0] or x["px_v"]
            if share >= U["madre_poda_share"] and v_ad == 0: poda.append({"id": x["id"], "name": x["name"], "gasto": x["gasto"], "share": share, "cpc": x["cpc"], "cpm": x["cpm"]})
        if v_conj >= U["madre_ventas_poda"]:
            poda_nota = (f"≥ {U['madre_ventas_poda']} ventas ({v_conj:.0f}): se pueden apagar los anuncios que gastan ≥ 10 % y no venden" if poda
                         else f"≥ {U['madre_ventas_poda']} ventas ({v_conj:.0f}) pero ningún anuncio gasta ≥ 10 % sin vender: nada que podar")
        else: poda_nota = f"{v_conj:.0f} ventas en el conjunto (< {U['madre_ventas_poda']}): no se apaga ningún anuncio" + (f"; candidatos cuando llegue: {', '.join(p['name'] for p in poda)}" if poda else "")
    rows_m.append({**c, "roas_vida": roas_vida, "sost": sost, "v_conj": v_conj, "estado": est, "razon": razon, "poda": poda if v_conj >= U["madre_ventas_poda"] else [], "poda_nota": poda_nota, "feas": det})

# ---------- sanidad ----------
sanidad = list(V.get("notas", []))
pix0 = [c["name"] for c in rows_c if c["pixel_cero"]]
if pix0: sanidad.append("píxel en 0 con ventas reales (solo vale la tienda): " + "; ".join(pix0[:12]) + (" …" if len(pix0) > 12 else ""))
sin_fuente = [c["name"] for c in rows_c if c["src"] == "-" and c["g8"] >= 20]
if sin_fuente and V.get("fuentes"): sanidad.append(f"{len(sin_fuente)} campañas con gasto ≥ 20 y ninguna venta real en ninguna fuente (¿UTM/sck rotos, tienda no volcada o no vende?): " + "; ".join(sin_fuente[:8]))
sin_entrega = [s for s in rows_a if s["estado"] == "SIN ENTREGA"]
if sin_entrega: sanidad.append(f"{len(sin_entrega)} conjuntos activos sin gasto en 8 días: " + "; ".join(f"{s['name']} · {s['camp'][:30]}" for s in sin_entrega[:6]))
if not DIARIO_CONJ: sanidad.append("ninguna fuente trae ventas por conjunto y por día: la racha de ceros se lee con el píxel (volcar conjunto_hoy/ayer/anteayer para afinar)")
if PX_SUBCUENTA: sanidad.append(f"{len(PX_SUBCUENTA)} campañas con ventas reales en días que el píxel marca 0: ahí la racha no se lee por píxel (sin veredicto de racha)")
confirmar = [s for s in rows_a if s.get("confirmar")]
if confirmar: sanidad.append(f"{len(confirmar)} apagados por racha leída con el píxel: confirmar en la tienda (ventas del conjunto hoy/ayer/anteayer) antes de ejecutar")
if sanidad_madres_px: sanidad.append("madres: sin ventas 30 d por conjunto en las fuentes; el conteo para la poda (50) sale del píxel de vida — volcar anuncio_30d de las tiendas de las madres")
# segunda pasada: tiendas donde hace falta la venta por conjunto y por día (racha no legible por píxel o apagado a confirmar)
TIENDA_DE_CAMP = {}
for row in V.get("filas", []):
    if row["nivel"] == "campana" and row.get("tienda"): TIENDA_DE_CAMP.setdefault(row["id"], row["tienda"])
segunda = collections.defaultdict(set)
for s in rows_a:
    necesita = s.get("confirmar") or (s["racha_modo"] is None and s["g8"] >= U["piso_gasto"] and s["src"] in ("impultienda",) and s["camp_id"] in PX_SUBCUENTA)
    if necesita and s["camp_id"] in TIENDA_DE_CAMP: segunda[TIENDA_DE_CAMP[s["camp_id"]]].add(s["camp"])
if segunda: sanidad.append(f"segunda pasada: volcar conjunto_hoy/ayer/anteayer de {len(segunda)} tiendas (lista en propuesta.json → segunda_pasada) y volver a correr cruce.py")
for a in M.values():
    for e in a["errores"]:
        if "falta" in e or "paginación" in e: sanidad.append(f"{a['name']}: {e}")

# ---------- totales y propuesta ----------
def tot(rows, g="g8", i="i8"):
    G = sum(x[g] for x in rows); I = sum(x[i] for x in rows); return {"gasto": G, "ingreso": I, "roas": r(I, G), "n": len(rows)}
apagar = [s for s in rows_a if s["estado"] == "OFF"]
camp_apagar_cbo = [c for c in apagar_camp if c["cbo"]]
bud_lib = sum((s["bud"] or 0) for s in apagar) + sum((c["bud"] or 0) for c in camp_apagar_cbo)
apag_tot = tot(apagar); apag_tot["gasto"] += sum(c["g8"] for c in camp_apagar_cbo); apag_tot["ingreso"] += sum(c["i8"] for c in camp_apagar_cbo); apag_tot["roas"] = r(apag_tot["ingreso"], apag_tot["gasto"])
act_camp = tot(rows_c)   # a nivel campaña: incluye lo que gastaron conjuntos ya apagados dentro de la ventana
act = tot([s for s in rows_a] + [c for c in rows_c if c["cbo"]]); act["n"] = act_camp["n"]   # lo vivo hoy: conjuntos ABO activos + campañas CBO (madres incluidas)
def pick(d, ks): return {k: d.get(k) for k in ks}
propuesta = {
    "hoy": HOY, "generado": AHORA.isoformat(timespec="seconds"), "fuentes": V.get("fuentes", []),
    "totales": {"activo": act, "activo_campanas": act_camp, "apagable": {**apag_tot, "conjuntos": len(apagar), "campanas": len(apagar_camp)},
                "queda": {"gasto": act["gasto"] - apag_tot["gasto"], "ingreso": act["ingreso"] - apag_tot["ingreso"], "roas": r(act["ingreso"] - apag_tot["ingreso"], act["gasto"] - apag_tot["gasto"])},
                "presupuesto_liberado_dia": bud_lib},
    "apagar_conjuntos": [pick(s, ("acc", "id", "name", "camp", "camp_id", "key", "g8", "v8", "i8", "roas", "bud", "edad", "razon", "serie_txt", "confirmar")) for s in sorted(apagar, key=lambda s: -s["g8"])],
    "apagar_campanas": [pick(c, ("acc", "id", "name", "key", "g8", "v8", "roas", "bud", "cbo", "razon")) for c in apagar_camp],
    "observacion": [pick(s, ("acc", "id", "name", "camp", "camp_id", "g8", "v8", "roas", "cpm", "ctr", "cpc", "razon", "serie_txt", "serie3", "racha_modo")) for s in rows_a if s["estado"] == "OBSERVACIÓN"],
    "base": [pick(s, ("acc", "id", "name", "camp", "key", "g8", "v8", "roas", "razon")) for s in rows_a if s["estado"] == "BASE"],
    "tramo": [pick(s, ("acc", "id", "name", "camp", "gvida", "estado", "razon")) for s in rows_a if s["estado"].startswith("TRAMO") or s["estado"] == "ESPERAR"],
    "surf": [pick(s, ("acc", "id", "name", "camp", "bud", "g8", "roas", "razon")) for s in rows_a if s["estado"] == "SURF"],
    "no_decidible": [pick(s, ("acc", "id", "name", "camp", "g8", "px8", "razon")) for s in rows_a if s["estado"] == "NO DECIDIBLE"],
    "cbo": [pick(c, ("acc", "id", "name", "key", "edad", "bud", "g8", "v8", "roas", "roas_h", "estado", "razon")) for c in rows_cbo],
    "productos": {"descartar": [p for p in rows_p if p["veredicto"] == "DESCARTAR"], "base_sola": [p for p in rows_p if p["veredicto"].startswith(("BASE", "EN EL CORTE"))], "todos": sorted(rows_p, key=lambda p: -p["g8"])},
    "madres": [pick(m, ("acc", "id", "name", "key", "start", "horas", "bud", "g8", "v8", "roas", "roas_vida", "sost", "roas_a", "roas_h", "v_conj", "estado", "razon", "poda", "poda_nota")) for m in sorted(rows_m, key=lambda m: m["start"] or "")],
    "sanidad": sanidad,
    "segunda_pasada": [{"tienda": t, "campanas": sorted(cs)} for t, cs in sorted(segunda.items())],
}
L.escribir_json(os.path.join(A.dir, "cruce.json"), {"hoy": HOY, "camp": rows_c, "adset": rows_a, "prod": rows_p, "madres": rows_m, "cbo": rows_cbo})
L.escribir_json(os.path.join(A.dir, "propuesta.json"), propuesta)
if A.guardar_estado:
    for s in rows_a:
        if s["estado"] == "OBSERVACIÓN" and s["id"] not in ESTADO["observaciones"]:
            ESTADO["observaciones"][s["id"]] = {"desde": HOY, "sentencia": L.dias_antes(HOY, -1), "nombre": f"{s['name']} · {s['camp']}", "nota": s["razon"]}
    for sid in [k for k, v in ESTADO["observaciones"].items() if v.get("sentencia", HOY) < HOY]: ESTADO["observaciones"].pop(sid)
    L.escribir_json(A.estado, ESTADO)

# ---------- impresión ----------
modo, filtro = A.modo, A.filtro.lower()
def acc(x): return x["acc"].replace("Cuenta ", "")[:12]
if modo == "resumen":
    T = propuesta["totales"]
    print(f"hoy {HOY} · corte {AHORA.strftime('%H:%M')} UTC · fuentes: {'; '.join(V.get('fuentes', [])) or 'SOLO PÍXEL'}")
    print(f"activo 7d+hoy (lo vivo: conjuntos ABO + CBO): gasto {act['gasto']:.0f} → ingreso real {act['ingreso']:.0f} (ROAS {act['roas']:.2f}, {act['n']} campañas)")
    print(f"  a nivel campaña (incluye conjuntos ya apagados en la ventana): {act_camp['gasto']:.0f} → {act_camp['ingreso']:.0f} ({act_camp['roas']:.2f})")
    print(f"apagable: {len(apagar)} conjuntos + {len(apagar_camp)} campañas: gasto {apag_tot['gasto']:.0f} → {apag_tot['ingreso']:.0f} ({apag_tot['roas']:.2f}); libera USD {bud_lib:.0f}/día")
    print(f"queda: {T['queda']['gasto']:.0f} → {T['queda']['ingreso']:.0f} ({T['queda']['roas']:.2f})")
    print("\n== APAGAR (conjuntos) ==")
    for s in propuesta["apagar_conjuntos"]: print(f"  {acc(s):12} {s['name'][:14]:14} {s['camp'][:42]:42} g8 {s['g8']:6.0f} v {s['v8']:3d} R {s['roas']:4.2f} bud {s['bud'] or 0:4.0f} | {s['razon'][:80]} | {s['id']}")
    print("== APAGAR (campañas) ==")
    for c in propuesta["apagar_campanas"]: print(f"  {acc(c):10} {c['name'][:50]:50} g8 {c['g8']:6.0f} v {c['v8']:3d} R {c['roas']:4.2f} | {c['razon'][:60]} | {c['id']}")
    print("== OBSERVACIÓN (sentencia: sin venta mañana → off) ==")
    for s in propuesta["observacion"]: print(f"  {acc(s):12} {s['name'][:14]:14} {s['camp'][:42]:42} g8 {s['g8']:6.0f} v {s['v8']:3d} R {s['roas']:4.2f} cpm {s['cpm']:4.0f} ctr {s['ctr']:4.2f} cpc {s['cpc']:4.2f} | px {s['serie3']} · racha por {s['racha_modo']} | {s['id']}")
    print("== BASE (1,5-1,9, se queda sin renovar) ==")
    for s in propuesta["base"]: print(f"  {acc(s):10} {s['name'][:14]:14} {s['camp'][:42]:42} g8 {s['g8']:6.0f} v {s['v8']:3d} R {s['roas']:4.2f}")
    print("== SURF (no se apagan por ROAS amplio) ==")
    for s in propuesta["surf"]: print(f"  {acc(s):10} {s['name'][:14]:14} {s['camp'][:42]:42} bud {s['bud'] or 0:4.0f} g8 {s['g8']:6.0f} R {s['roas']:4.2f}")
    print("== NO DECIDIBLE (sin fuente real) ==")
    for s in propuesta["no_decidible"]: print(f"  {acc(s):10} {s['name'][:14]:14} {s['camp'][:42]:42} g8 {s['g8']:6.0f} px {s['px8']:3.0f}")
    print("== TRAMO / ESPERAR ==")
    for s in propuesta["tramo"]: print(f"  {acc(s):10} {s['name'][:14]:14} {s['camp'][:42]:42} {s['estado']:14} | {s['razon'][:60]}")
    print("== CBO (pre-escalas y Pocket: se juzga la campaña) ==")
    for c in propuesta["cbo"]: print(f"  {acc(c):10} {c['name'][:50]:50} d{c['edad']:2d} bud {c['bud'] or 0:4.0f} g8 {c['g8']:6.0f} v {c['v8']:3d} R {c['roas']:4.2f} | {c['estado']}: {c['razon'][:60]} | {c['id']}")
    print("== PRODUCTOS (solo los que no están OK) ==")
    for p in propuesta["productos"]["todos"]:
        if p["veredicto"] != "OK": print(f"  {p['key']:40} g8 {p['g8']:6.0f} v {p['v8']:3d} R {p['roas']:4.2f} base {p['roas_base']:4.2f} 3d {p['base3']:4.2f} | {p['veredicto']}")
    print("== MADRES ==")
    for m in propuesta["madres"]:
        rv = "-" if m["roas_vida"] is None else f"{m['roas_vida']:.2f}"
        print(f"  {acc(m):10} {m['name'][:46]:46} {m['horas']:4.0f}h bud {m['bud'] or 0:3.0f} vida {rv:>5} 3d {m['sost']:4.2f} ayer {m['roas_a']:4.2f} hoy {m['roas_h']:4.2f} | {m['estado']}: {m['razon'][:70]} | {m['id']}")
        if m["poda_nota"]: print(f"      poda: {m['poda_nota'][:120]}")
        for p in m["poda"]: print(f"        apagar {p['name']} gasto {p['gasto']:.0f} ({100 * p['share']:.0f} %) cpc {p['cpc']:.2f} | {p['id']}")
    print("== SANIDAD ==")
    for n in sanidad: print("  ", n[:170])
elif modo == "camp":
    print(f"{'cuenta':10} {'inicio':10} {'g8':>6} {'v':>3} {'ingr':>7} {'ROAS':>5} | {'ayer R':>6} {'hoy R':>6} {'3d':>5} | src      campaña")
    for c in sorted(rows_c, key=lambda c: -c["g8"]):
        if filtro and filtro not in c["name"].lower(): continue
        print(f"{acc(c):10} {c['start'] or c['created']:10} {c['g8']:6.0f} {c['v8']:3d} {c['i8']:7.0f} {c['roas']:5.2f} | {c['roas_a']:6.2f} {c['roas_h']:6.2f} {c['roas_3d']:5.2f} | {c['src'][:8]:8} {c['name'][:60]}")
elif modo == "prod":
    print(f"{'producto:mercado':40} {'n':>2} {'edad':>4} {'g8':>6} {'v':>4} {'ingr':>7} {'ROAS':>5} {'base':>5} {'3d':>5} | veredicto")
    for p in sorted(rows_p, key=lambda p: -p["g8"]): print(f"{p['key']:40} {p['n']:2d} {p['edad']:4d} {p['g8']:6.0f} {p['v8']:4d} {p['i8']:7.0f} {p['roas']:5.2f} {p['roas_base']:5.2f} {p['base3']:5.2f} | {p['veredicto']}")
elif modo == "adset":
    for s in sorted(rows_a, key=lambda s: (s["camp"], -s["g8"])):
        if filtro and filtro not in (s["camp"] + " " + s["name"]).lower(): continue
        print(f"{acc(s):8} bud {s['bud'] or 0:4.0f} d{s['edad']:2d} g8 {s['g8']:6.1f} v {s['v8']:2d} R {s['roas']:4.2f} px {s['px8']:2.0f} | cpm {s['cpm']:4.0f} ctr {s['ctr']:4.2f} cpc {s['cpc']:4.2f} lpv {s['lpv']:4.0f} ic {s['ic']:3.0f} | {s['serie_txt'][-40:]:40} | {s['estado']:12} {s['name'][:14]:14} {s['camp'][:40]} | {s['razon'][:50]}")
elif modo == "madres":
    for m in rows_m:
        rv = "-" if m["roas_vida"] is None else f"{m['roas_vida']:.2f}"
        print(f"{acc(m):10} {m['name'][:50]:50} inicio {m['start']} {m['horas']:4.0f}h bud {m['bud'] or 0:3.0f} g8 {m['g8']:5.0f} v {m['v8']:3d} R {m['roas']:4.2f} vida {rv} 3d {m['sost']:4.2f} ayer {m['roas_a']:4.2f} hoy {m['roas_h']:4.2f} conj {m['v_conj']:.0f} | {m['estado']} — {m['razon']}")
        print("    ", m["poda_nota"])
elif modo == "cbo":
    for c in rows_cbo: print(f"{acc(c):10} {c['name'][:55]:55} d{c['edad']:2d} bud {c['bud'] or 0:4.0f} g8 {c['g8']:6.0f} v {c['v8']:3d} R {c['roas']:4.2f} hoy {c['roas_h']:4.2f} | {c['estado']}: {c['razon']}")
