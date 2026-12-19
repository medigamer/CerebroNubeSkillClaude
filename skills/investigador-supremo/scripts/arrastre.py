# -*- coding: utf-8 -*-
"""arrastre.py — vista PRODUCTO × MERCADO de arrastre: cuánto gastó y cuánto vendió de verdad cada producto × mercado en
3 d / 8 d / 30 d / vida, desde cuándo corre y cuánto pierde, con el criterio DURO de descarte (v1, 08-11-2026).
Lee <dir>/meta/raw/<cuenta>/campaign_<ventana>.json (volcado crudo, formato del conector), <dir>/meta/<cuenta>.json
(adsets_daily, armado por meta_armar.py) y <dir>/ventas/normalizado.json (ventas.py). Escribe <dir>/arrastre.json e
imprime la tabla (≤ 70 líneas).  Uso: python -X utf8 arrastre.py --dir <corrida> [--config cfg] [--min-gasto 10]
"""
import os, sys, json, argparse, datetime, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lib_norm as L
ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True); ap.add_argument("--config", default=None)
ap.add_argument("--min-gasto", type=float, default=10); ap.add_argument("--lineas", type=int, default=70); A = ap.parse_args()
cfg = L.cargar_config(A.config); hoy = L.dia_negocio(cfg); H = datetime.date.fromisoformat(hoy)
ayer, anteayer = L.dias_antes(hoy, 1), L.dias_antes(hoy, 2)
PRIO = {"hotmart": 0, "impultienda": 1, "imc": 2, "csv": 3}

def raw(aid, nombre):
    p = os.path.join(A.dir, "meta", "raw", aid, nombre)
    if not os.path.exists(p): return None
    d = json.load(open(p, encoding="utf-8")); return d.get("ad_entities") if isinstance(d, dict) else d

def nuevo(): return {"campanas": {}, "gasto": collections.Counter(), "ventas": collections.Counter(), "ingreso": collections.Counter(),
                     "activas": 0, "total": 0, "lanzado": None, "cuentas": set(), "fuentes": set()}
K = collections.defaultdict(nuevo)
camp_key = {}; sin_cuenta = []
for acc in L.cuentas_por_id(cfg).values():
    aid = acc["id"]; fx = L.fx_cuenta(cfg, aid, acc.get("moneda"))
    mx = raw(aid, "campaign_maximum.json")
    if mx is None: sin_cuenta.append(acc["nombre"]); continue
    for w, nom in (("vida", "campaign_maximum.json"), ("30d", "campaign_last_30d.json"), ("8d", "campaign_last_7d.json"),
                   ("hoy", "campaign_today.json"), ("ayer", "campaign_yesterday.json")):
        for e in raw(aid, nom) or []:
            c = L.ent(e, fx); k = L.key(c["name"], cfg); camp_key[c["id"]] = k
            if c["gasto"] <= 0 and w != "vida": continue
            K[k]["gasto"][w] += c["gasto"]; K[k]["cuentas"].add(acc["nombre"])
            if w == "vida":
                K[k]["total"] += 1
                K[k]["campanas"][c["id"]] = {"nombre": c["name"], "estado": c["status"], "gasto_vida": round(c["gasto"], 2), "start": c["start"], "cuenta": acc["nombre"]}
                if c["status"] == "ACTIVE": K[k]["activas"] += 1
                if c["gasto"] > 0 and c["start"] and (K[k]["lanzado"] is None or c["start"] < K[k]["lanzado"]): K[k]["lanzado"] = c["start"]
    arm = os.path.join(A.dir, "meta", f"{aid}.json")   # día por día (anteayer) desde el armado
    if os.path.exists(arm):
        d = json.load(open(arm, encoding="utf-8"))
        for e in d.get("adsets_daily") or []:
            c = L.ent(e, fx); k = camp_key.get(c["campaign_id"]) or L.key(c["campaign_name"], cfg)
            if c["date_start"] == anteayer: K[k]["gasto"]["anteayer"] += c["gasto"]
for k in K:
    K[k]["gasto"]["8d"] += K[k]["gasto"]["hoy"]; K[k]["gasto"]["30d"] += K[k]["gasto"]["hoy"]
    K[k]["gasto"]["3d"] = K[k]["gasto"]["hoy"] + K[k]["gasto"]["ayer"] + K[k]["gasto"]["anteayer"]

# ventas reales por campaña: primero se SUMAN las filas de una misma fuente (impultienda trae varias filas por
# campaña: una por conjunto/anuncio), después una sola fuente por (campaña, período), la de mayor prioridad
V = L.ventas_norm(A.dir); porfuente = {}
for f in V.get("filas", []):
    if f["nivel"] != "campana": continue
    kk = (f["id"], f["periodo"], f["fuente"])
    if kk not in porfuente: porfuente[kk] = {"id": f["id"], "periodo": f["periodo"], "fuente": f["fuente"], "nombre": f.get("nombre"), "ventas": 0, "ingreso": 0.0}
    porfuente[kk]["ventas"] += f["ventas"]; porfuente[kk]["ingreso"] += f["ingreso"]
mejor = {}
for f in porfuente.values():
    kk = (f["id"], f["periodo"]); pr = PRIO.get(f["fuente"], 9)
    if kk not in mejor or pr < PRIO.get(mejor[kk]["fuente"], 9): mejor[kk] = f
sin_meta = collections.Counter()
for (cid, per), f in mejor.items():
    k = camp_key.get(cid)
    if not k: k = L.key(f.get("nombre") or "", cfg); sin_meta[k] += f["ventas"]
    K[k]["ventas"][per] += f["ventas"]; K[k]["ingreso"][per] += f["ingreso"]; K[k]["fuentes"].add(f["fuente"])
for k in K:
    for per in ("hoy", "ayer", "anteayer"): K[k]["ventas"]["3d"] += K[k]["ventas"][per]; K[k]["ingreso"]["3d"] += K[k]["ingreso"][per]

def roas(k, w): g = K[k]["gasto"][w]; return (K[k]["ingreso"][w] / g) if g > 0 else None
def dia(k): return (H - datetime.date.fromisoformat(K[k]["lanzado"])).days + 1 if K[k]["lanzado"] else None

def duro(k):
    """criterio DURO v1: sin segunda oportunidad después del día 7; a 30 d manda el arrastre."""
    d = dia(k); g8 = K[k]["gasto"]["8d"]; r8, r3, r30 = roas(k, "8d"), roas(k, "3d"), roas(k, "30d")
    if K[k]["activas"] == 0: return "apagado"
    if d is None or d < 4 or g8 < 30: return "sin veredicto (día %s, 8 d %.0f)" % (d, g8)
    if r8 is not None and r8 >= 1.9:
        return "OK" if (r30 is None or r30 >= 1.5 or d < 14) else "OK 8 d, pero 30 d %.2f: solo base" % r30
    if r8 is not None and 1.5 <= r8 < 1.9:
        if d >= 14 and (r30 or 0) < 1.5: return "DESCARTAR (arrastre: 30 d %.2f, día %d)" % (r30 or 0, d)
        return "BASE SOLA, sin renovar"
    if (r3 or 0) >= 1.9 and K[k]["ventas"]["3d"] >= 2: return "BASE SOLA (3 d %.2f lo rescata)" % r3
    if d >= 7: return "DESCARTAR (día %d, 8 d %.2f, 3 d %.2f)" % (d, r8 or 0, r3 or 0)
    if (r3 or 0) < 1.5: return "DESCARTAR (día %d, 8 d %.2f, 3 d %.2f)" % (d, r8 or 0, r3 or 0)
    return "EN EL CORTE (día %d, 8 d %.2f, 3 d %.2f)" % (d, r8 or 0, r3 or 0)

filas = []
for k in K:
    if K[k]["gasto"]["30d"] < A.min_gasto and K[k]["activas"] == 0: continue
    f = {"key": k, "lanzado": K[k]["lanzado"], "dia": dia(k), "activas": K[k]["activas"], "campanas": K[k]["total"],
         "cuentas": sorted(K[k]["cuentas"]), "fuentes": sorted(K[k]["fuentes"]),
         "gasto": {w: round(K[k]["gasto"][w], 2) for w in ("hoy", "3d", "8d", "30d", "vida")},
         "ventas": {w: K[k]["ventas"][w] for w in ("3d", "8d", "30d")},
         "ingreso": {w: round(K[k]["ingreso"][w], 2) for w in ("3d", "8d", "30d")},
         "roas": {w: (round(roas(k, w), 2) if roas(k, w) is not None else None) for w in ("3d", "8d", "30d")},
         "pl_30d": round(K[k]["ingreso"]["30d"] - K[k]["gasto"]["30d"], 2), "pl_8d": round(K[k]["ingreso"]["8d"] - K[k]["gasto"]["8d"], 2),
         "duro": duro(k), "detalle": K[k]["campanas"]}
    filas.append(f)
filas.sort(key=lambda f: -f["gasto"]["30d"])
grupos = collections.OrderedDict((("viejos (día ≥ 14)", lambda d: d is not None and d >= 14), ("medios (día 7-13)", lambda d: d is not None and 7 <= d < 14),
                                  ("nuevos (día < 7)", lambda d: d is not None and d < 7), ("sin fecha", lambda d: d is None)))
res = {}
for gn, fn in grupos.items():
    sel = [f for f in filas if fn(f["dia"]) and f["activas"] > 0]
    res[gn] = {"n": len(sel), "gasto_8d": round(sum(f["gasto"]["8d"] for f in sel), 2), "ingreso_8d": round(sum(f["ingreso"]["8d"] for f in sel), 2),
               "gasto_30d": round(sum(f["gasto"]["30d"] for f in sel), 2), "ingreso_30d": round(sum(f["ingreso"]["30d"] for f in sel), 2),
               "perdedores_8d": [f["key"] for f in sel if f["pl_8d"] < 0], "pl_8d_perdedores": round(sum(f["pl_8d"] for f in sel if f["pl_8d"] < 0), 2)}
out = {"hoy": hoy, "cuentas_sin_volcado": sin_cuenta, "ventas_sin_campana_en_meta": dict(sin_meta), "fuentes": V.get("fuentes"), "notas": V.get("notas"), "grupos": res, "filas": filas}
L.escribir_json(os.path.join(A.dir, "arrastre.json"), out)
R = lambda v: "—" if v is None else f"{v:.2f}"
print(f"hoy {hoy} · {len(filas)} producto×mercado · sin volcado de Meta: {', '.join(sin_cuenta) or 'ninguna'} · ventas con campaña fuera del volcado: {sum(sin_meta.values())}")
print("grupo | n activos | gasto 8d | ingreso 8d | ROAS 8d | gasto 30d | ingreso 30d | ROAS 30d | perdedores 8d (P&L)")
for gn, r in res.items():
    r8 = r["ingreso_8d"] / r["gasto_8d"] if r["gasto_8d"] else None; r30 = r["ingreso_30d"] / r["gasto_30d"] if r["gasto_30d"] else None
    print(f"{gn} | {r['n']} | {r['gasto_8d']:.0f} | {r['ingreso_8d']:.0f} | {R(r8)} | {r['gasto_30d']:.0f} | {r['ingreso_30d']:.0f} | {R(r30)} | {len(r['perdedores_8d'])} ({r['pl_8d_perdedores']:.0f})")
print("\nkey | día | act/tot | hoy | g3d v3d R3d | g8d v8d R8d | g30d v30d R30d | P&L 8d | P&L 30d | vida | DURO")
for f in filas[:A.lineas]:
    g, v, r = f["gasto"], f["ventas"], f["roas"]
    print(f"{f['key']} | {f['dia']} | {f['activas']}/{f['campanas']} | {g['hoy']:.0f} | {g['3d']:.0f} {v['3d']} {R(r['3d'])} | {g['8d']:.0f} {v['8d']} {R(r['8d'])} | {g['30d']:.0f} {v['30d']} {R(r['30d'])} | {f['pl_8d']:.0f} | {f['pl_30d']:.0f} | {g['vida']:.0f} | {f['duro']}")
