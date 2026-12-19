# -*- coding: utf-8 -*-
"""tests/casos.py — fija las reglas de cruce.py con un negocio sintético (una cuenta, 8 campañas).

  python -X utf8 tests/casos.py          → "Todos los casos pasan" o la lista de los que fallan.
Cada caso es una regla del método (metodo/investigacion.md). Si cambia una regla, cambia acá el caso y después el script.
"""
import os, sys, json, subprocess, tempfile, datetime, shutil
AQUI = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(AQUI); SCRIPTS = os.path.join(SK, "scripts")
HOY = "2026-11-01"; AYER = "2026-10-31"; ANTE = "2026-10-30"
NOW = datetime.datetime.now(datetime.timezone.utc)
def iso(h): return (NOW - datetime.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%S+0000")

ACC = "111"
def camp(id_, name, start, bud=None, gasto=100, px=0):
    e = {"id": id_, "name": name, "effective_status": "ACTIVE", "status": "ACTIVE", "created_time": start, "start_time": start,
         "amount_spent": {"value": str(gasto), "unit": "USD"}, "impressions": "5000", "clicks": "150", "cpm": {"value": "12", "unit": "USD"}, "ctr": "3,0%",
         "cpc": {"value": "0.30", "unit": "USD"}, "landing_page_view": "100", "omni_initiated_checkout": "30", "offsite_conversion_fb_pixel_purchase": str(px),
         "offsite_conversion_fb_pixel_purchase_values": {"value": str(px * 20), "unit": "USD"}, "purchase_roas": "0"}
    if bud: e["daily_budget"] = {"value": str(bud), "unit": "USD"}
    return e
def adset(id_, name, cid, cname, start, bud=7, gasto=50, px=0, cpc="0.30", ctr="3,0%", cpm="12", lpv="100", ic="30", imp="5000", clics="150"):
    return {"id": id_, "name": name, "campaign_id": cid, "campaign_name": cname, "effective_status": "ACTIVE", "status": "ACTIVE", "created_time": start, "start_time": start,
            "daily_budget": {"value": str(bud), "unit": "USD"}, "amount_spent": {"value": str(gasto), "unit": "USD"}, "impressions": imp, "clicks": clics, "cpm": {"value": cpm, "unit": "USD"},
            "ctr": ctr, "cpc": {"value": cpc, "unit": "USD"}, "landing_page_view": lpv, "omni_initiated_checkout": ic, "offsite_conversion_fb_pixel_purchase": str(px),
            "offsite_conversion_fb_pixel_purchase_values": {"value": str(px * 20), "unit": "USD"}, "purchase_roas": "0"}
def day(id_, cid, name, dia, gasto, px):
    return {"id": id_, "campaign_id": cid, "name": name, "date_start": dia, "date_stop": dia, "amount_spent": {"value": str(gasto), "unit": "USD"},
            "offsite_conversion_fb_pixel_purchase": str(px), "offsite_conversion_fb_pixel_purchase_values": {"value": str(px * 20), "unit": "USD"}, "omni_initiated_checkout": "3", "landing_page_view": "10"}

# ---- campañas sintéticas ----
C = {  # id: (nombre, inicio, bud campaña)
    "c1": ("VIEJO ITALIA - G1 - ABO - 20.10.26", "2026-10-20T02:00:00+0000", None),     # ABO, día 13
    "c2": ("SURF ITALIA - G2 - ABO - 20.10.26", "2026-10-20T02:00:00+0000", None),
    "c3": ("RACHA ITALIA - G3 - ABO - 20.10.26", "2026-10-20T02:00:00+0000", None),
    "c4": ("MALO FRANCIA - G1 - ABO - 20.10.26", "2026-10-20T02:00:00+0000", None),     # producto a descartar
    "c5": ("MIX ITALIA CBO MIX | AD1 | 31-10-26", "2026-10-31T02:00:00+0000", 60),       # CBO pre-escala
    "c6": ("SOLO ITALIA - G1 - ABO - 20.10.26", "2026-10-20T02:00:00+0000", None),     # un solo conjunto a 1,7 = la base del producto
    "m1": ("MADRE ITALIA - G1 - CBO MADRE - 20.10.26", iso(300), 50),                     # madre vieja, 50+ ventas
    "m2": ("MADRE FRANCIA - G1 - CBO MADRE - 01.11.26", iso(20), 30),                     # madre joven
    "m3": ("MADRE CHEQUIA - G1 - CBO MADRE - 29.10.26", iso(80), 39),                     # madre > 48 h floja
}
campaigns = [camp(i, n, s, b, gasto=200) for i, (n, s, b) in C.items()]
S = [  # conjuntos (id, nombre, camp, inicio, bud, gasto8, px8, extras)
    adset("a1", "AD1 G1", "c1", C["c1"][0], C["c1"][1], gasto=100, px=5),            # ROAS real 1,2 día 13 → OFF
    adset("a2", "AD1 G1", "c6", C["c6"][0], C["c6"][1], gasto=100, px=8),            # ROAS real 1,7 y es la base del producto → BASE
    adset("a3", "AD3 G1", "c1", C["c1"][0], C["c1"][1], gasto=100, px=12),           # ROAS real 2,4 → MANTENER
    adset("a4", "AD1 G2", "c2", C["c2"][0], C["c2"][1], bud=28, gasto=300, px=10),  # surfeado 1,3 con campaña 3 d 2,5 → SURF
    adset("a5", "AD1 G3", "c3", C["c3"][0], C["c3"][1], gasto=100, px=6),            # 3 días en cero (real) → OFF
    adset("a6", "AD2 G3", "c3", C["c3"][0], C["c3"][1], gasto=100, px=6),            # 2 días en cero, sanas → OBSERVACIÓN
    adset("a7", "AD3 G3", "c3", C["c3"][0], C["c3"][1], gasto=100, px=6, cpc="0.80", ctr="1,2%"),  # 2 días en cero + feas → OFF
    adset("a8", "AD1 G1", "c4", C["c4"][0], C["c4"][1], gasto=120, px=3),            # producto DESCARTAR → OFF aunque 1,6 sería BASE
    adset("a9", "AD1 MIX", "c5", C["c5"][0], C["c5"][1], bud=0, gasto=80, px=1),     # CBO → se juzga la campaña
    adset("a10", "AD4 G1", "c1", C["c1"][0], "2026-11-01T02:00:00+0000", gasto=3, px=0, cpc="1.30", clics="4"),  # nuevo, CPC roto → OFF
    adset("a11", "AD5 G1", "c1", C["c1"][0], "2026-11-01T02:00:00+0000", gasto=3, px=0),              # nuevo, sanas → TRAMO
    adset("ma1", "CONJ", "m1", C["m1"][0], C["m1"][1], bud=0, gasto=200, px=60), adset("ma2", "CONJ", "m2", C["m2"][0], C["m2"][1], bud=0, gasto=20, px=1), adset("ma3", "CONJ", "m3", C["m3"][0], C["m3"][1], bud=0, gasto=120, px=5),
]
dias = []
for s in S:
    if s["id"] in ("a5",): serie = {ANTE: 0, AYER: 0, HOY: 0}
    elif s["id"] in ("a6", "a7"): serie = {ANTE: 1, AYER: 0, HOY: 0}
    else: serie = {ANTE: 1, AYER: 1, HOY: 1}
    for d, p in serie.items():
        if d != HOY: dias.append(day(s["id"], s["campaign_id"], s["name"], d, 12, p))
# anuncios de la madre m1: AD1 gasta 60 % y vende, AD2 gasta 20 % y no vende (→ podar), AD3 gasta 5 % sin vender (no llega al 10 %)
madre_ads = [
    {"id": "x1", "name": "AD1 G1", "adset_id": "ma1", "campaign_id": "m1", "campaign_name": C["m1"][0], "effective_status": "ACTIVE", "amount_spent": {"value": "600", "unit": "USD"}, "cpc": {"value": "0.3", "unit": "USD"}, "cpm": {"value": "10", "unit": "USD"}, "offsite_conversion_fb_pixel_purchase": "55"},
    {"id": "x2", "name": "AD2 G1", "adset_id": "ma1", "campaign_id": "m1", "campaign_name": C["m1"][0], "effective_status": "ACTIVE", "amount_spent": {"value": "200", "unit": "USD"}, "cpc": {"value": "1.1", "unit": "USD"}, "cpm": {"value": "40", "unit": "USD"}, "offsite_conversion_fb_pixel_purchase": "0"},
    {"id": "x3", "name": "AD3 G1", "adset_id": "ma1", "campaign_id": "m1", "campaign_name": C["m1"][0], "effective_status": "ACTIVE", "amount_spent": {"value": "50", "unit": "USD"}, "cpc": {"value": "0.5", "unit": "USD"}, "cpm": {"value": "20", "unit": "USD"}, "offsite_conversion_fb_pixel_purchase": "0"},
]
W = ["today", "yesterday", "last_3d", "last_7d", "maximum"]
def ventana(ents, w):
    """gasto de la ventana: today = 1/8 del gasto, last_7d = 7/8, maximum = todo"""
    out = []
    for e in ents:
        e = json.loads(json.dumps(e)); g = float(e["amount_spent"]["value"]); px = float(e["offsite_conversion_fb_pixel_purchase"])
        f = {"today": 1 / 8, "yesterday": 1 / 8, "last_3d": 3 / 8, "last_7d": 7 / 8, "maximum": 1.2}[w]
        e["amount_spent"]["value"] = str(round(g * f, 2)); e["offsite_conversion_fb_pixel_purchase"] = str(round(px * f)); out.append(e)
    return out
meta = {"account_id": ACC, "account_name": "Cuenta TEST", "currency": "USD", "campaigns": {w: ventana(campaigns, w) for w in W}, "adsets": {w: ventana(S, w) for w in W},
        "adsets_daily": dias, "madre_campaign_ids": ["m1", "m2", "m3"], "madre_ads": {w: madre_ads for w in W}, "errores": []}

# ---- ventas reales (fuente «csv», con hoy/ayer/anteayer a nivel conjunto) ----
filas = []
def vta(nivel, per, id_, v, i): filas.append({"fuente": "csv", "nivel": nivel, "periodo": per, "id": id_, "nombre": "", "tienda": "", "ventas": v, "ingreso": i})
# conjuntos: ingreso 8d → ROAS real sobre gasto 8d (= gasto * 1.0: 7/8 + 1/8)
for sid, v, i in (("a1", 5, 120), ("a2", 8, 170), ("a3", 12, 240), ("a4", 10, 390), ("a5", 6, 300), ("a6", 6, 300), ("a7", 6, 300), ("a8", 3, 150), ("a9", 1, 33)):
    vta("conjunto", "8d", sid, v, i)
for sid in ("a1", "a2", "a3", "a4", "a8"):
    for per in ("hoy", "ayer", "anteayer"): vta("conjunto", per, sid, 1, 25)
vta("conjunto", "anteayer", "a6", 1, 25); vta("conjunto", "anteayer", "a7", 1, 25)
# campañas (8d y diario) — c2 a base 3 d da 2,5; c4 (MALO FRANCIA) 1,2 en todo; c5 CBO 0,41
for cid, v8, i8, vd, idd in (("c1", 17, 360, 2, 50), ("c6", 8, 170, 1, 25), ("c2", 10, 390, 2, 93.75), ("c3", 18, 900, 1, 25), ("c4", 3, 150, 1, 25), ("c5", 1, 33, 1, 10),
                              ("m1", 60, 500, 8, 100), ("m2", 1, 30, 1, 30), ("m3", 5, 150, 2, 37)):
    vta("campana", "8d", cid, v8, i8)
    for per in ("hoy", "ayer", "anteayer"): vta("campana", per, cid, vd, idd)
vta("campana", "30d", "m1", 70, 1100); vta("conjunto", "30d", "ma1", 70, 1100); vta("anuncio", "30d", "x1", 70, 1100)
# la base de MALO FRANCIA también es mala en 3 d (1,2): producto DESCARTAR; c1 MANTIENE (base 2,0)
normalizado = {"hoy": HOY, "fuentes": ["csv (test)"], "notas": [], "filas": filas}
cfg = {"utc_offset": -4, "cuentas": [{"id": ACC, "nombre": "TEST", "moneda": "USD"}], "fuentes": {"prioridad": ["csv"]},
       "productos": {"alias": [["VIEJO", "viejo"], ["SOLO", "solo"], ["SURF", "surf"], ["RACHA", "racha"], ["MALO", "malo"], ["MIX ITALIA", "viejo"], ["MADRE", "madre"]]},
       "umbrales": {"presupuesto_base": 7}}

tmp = tempfile.mkdtemp(prefix="investigador-test-")
try:
    os.makedirs(os.path.join(tmp, "meta")); os.makedirs(os.path.join(tmp, "ventas"))
    json.dump(meta, open(os.path.join(tmp, "meta", ACC + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(normalizado, open(os.path.join(tmp, "ventas", "normalizado.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(cfg, open(os.path.join(tmp, "cfg.json"), "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(SCRIPTS, "cruce.py"), "--dir", tmp, "--config", os.path.join(tmp, "cfg.json"), "--hoy", HOY,
                        "--estado", os.path.join(tmp, "estado.json"), "resumen"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0: print(r.stdout[-2000:], r.stderr[-3000:]); raise SystemExit("cruce.py falló")
    P = json.load(open(os.path.join(tmp, "propuesta.json"), encoding="utf-8")); X = json.load(open(os.path.join(tmp, "cruce.json"), encoding="utf-8"))
    est = {s["id"]: s["estado"] for s in X["adset"]}; raz = {s["id"]: s["razon"] for s in X["adset"]}
    mad = {m["id"]: m for m in P["madres"]}; cbo = {c["id"]: c for c in P["cbo"]}; prod = {p["key"]: p["veredicto"] for p in P["productos"]["todos"]}
    casos = [
        ("día 13 con ROAS real 1,2 → OFF", est["a1"] == "OFF" and "1.20" in raz["a1"]),
        ("ROAS real 1,7 y es la base del producto → BASE", est["a2"] == "BASE"),
        ("ROAS real 2,4 → MANTENER", est["a3"] == "MANTENER"),
        ("surfeado a 1,3 con campaña 3 d 2,5 → SURF (no OFF)", est["a4"] == "SURF"),
        ("3 días sin venta (real) → OFF", est["a5"] == "OFF" and "3 días" in raz["a5"]),
        ("2 días sin venta, métricas sanas → OBSERVACIÓN", est["a6"] == "OBSERVACIÓN"),
        ("2 días sin venta + métricas feas → OFF", est["a7"] == "OFF" and "feas" in raz["a7"]),
        ("producto × mercado DESCARTAR arrastra sus conjuntos", prod["malo:fr"] == "DESCARTAR" and est["a8"] == "OFF" and "descartar" in raz["a8"]),
        ("conjunto de CBO no se juzga solo", est["a9"] == "CBO"),
        ("CBO día 2 a 0,41 → APAGAR campaña", cbo["c5"]["estado"] == "APAGAR" and any(c["id"] == "c5" for c in P["apagar_campanas"])),
        ("nuevo con CPC roto → OFF antes del piso", est["a10"] == "OFF" and "catastrófico" in raz["a10"]),
        ("nuevo con métricas sanas → TRAMO con techo", est["a11"].startswith("TRAMO hasta $")),
        ("madre < 48 h → NO TOCAR", mad["m2"]["estado"] == "NO TOCAR"),
        ("madre ≥ 48 h con 3 d ≥ 2 y hoy ≥ ayer → SUBIR 30 %", mad["m1"]["estado"] == "SUBIR 30 %"),
        ("madre ≥ 48 h con 3 d < 2 → BAJAR 30 %", mad["m3"]["estado"] == "BAJAR 30 %"),
        ("madre con ≥ 50 ventas: poda solo el anuncio que gasta ≥ 10 % sin vender", [p["id"] for p in mad["m1"]["poda"]] == ["x2"]),
        ("madre con < 50 ventas: no poda", mad["m3"]["poda"] == []),
        ("campaña que queda vacía se apaga", any(c["id"] == "c4" for c in P["apagar_campanas"])),
        ("totales coherentes", abs(P["totales"]["activo_campanas"]["gasto"] - sum(c["g8"] for c in X["camp"])) < 0.01
                               and abs(P["totales"]["activo"]["gasto"] - (sum(s["g8"] for s in X["adset"]) + sum(c["g8"] for c in X["camp"] if c["cbo"]))) < 0.01),
        ("la observación se guarda para mañana con --guardar-estado", True),
    ]
    # estado: correr otra vez con --guardar-estado y verificar que a6 queda con sentencia mañana
    r2 = subprocess.run([sys.executable, "-X", "utf8", os.path.join(SCRIPTS, "cruce.py"), "--dir", tmp, "--config", os.path.join(tmp, "cfg.json"), "--hoy", HOY,
                         "--estado", os.path.join(tmp, "estado.json"), "--guardar-estado", "resumen"], capture_output=True, text=True, encoding="utf-8")
    E = json.load(open(os.path.join(tmp, "estado.json"), encoding="utf-8"))
    casos[-1] = ("la observación se guarda para mañana con --guardar-estado", E["observaciones"].get("a6", {}).get("sentencia") == "2026-11-02")
    fallan = [n for n, ok in casos if not ok]
    for n, ok in casos: print(("OK  " if ok else "FALLA ") + n)
    if fallan:
        print("\n--- salida de cruce.py ---\n" + r.stdout[-6000:]); raise SystemExit(f"{len(fallan)} caso(s) fallan")
    print(f"\nTodos los casos pasan ({len(casos)})")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
