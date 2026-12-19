# -*- coding: utf-8 -*-
"""meta_armar.py — junta los resultados crudos del conector de Meta en un JSON por cuenta.

Uso:  python -X utf8 meta_armar.py --dir <carpeta de la corrida> [--config investigador-supremo.json]

Espera, por cuenta, la carpeta <dir>/meta/raw/<account_id>/ con un archivo por llamada a ads_get_ad_entities
(el texto del resultado tal cual, o el .txt que el harness guarda cuando el resultado es grande):
  campaign_<ventana>.json     ventana ∈ today · yesterday · last_3d · last_7d · maximum  (nivel campaign)
  adset_<ventana>.json        (nivel adset)
  adset_daily.json            (nivel adset, date_preset maximum, time_increment "1")
  ad_<ventana>.json           (nivel ad, solo de las campañas madre; opcional)
  *_p2.json, *_p3.json …      páginas siguientes de la misma llamada (se concatenan)
Escribe <dir>/meta/<account_id>.json con {account_id, account_name, currency, campaigns{ventana:[…]}, adsets{…}, adsets_daily[…], madre_ads{…}, errores[…]}.
"""
import os, sys, json, glob, re, argparse, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib_norm as L

ap = argparse.ArgumentParser(); ap.add_argument("--dir", required=True); ap.add_argument("--config", default=None)
A = ap.parse_args(); cfg = L.cargar_config(A.config); C = L.cuentas_por_id(cfg)
RAW = os.path.join(A.dir, "meta", "raw")

def leer(f):
    txt = open(f, encoding="utf-8", errors="replace").read().strip()
    m = re.search(r"saved to ([A-Za-z]:[^\n]*?\.txt|/[^\n]*?\.txt)", txt)
    if txt.startswith("Error: result") and m and os.path.exists(m.group(1)):
        txt = open(m.group(1), encoding="utf-8", errors="replace").read().strip()
    if txt.startswith("Error"): return None, txt[:300]
    try: d = json.loads(txt)
    except Exception as e: return None, f"JSON ilegible: {e}"
    ents = d.get("ad_entities") if isinstance(d, dict) else d
    if isinstance(ents, str): ents = json.loads(ents)
    if ents is None: ents = []
    pag = (d.get("pagination") or {}) if isinstance(d, dict) else {}
    return ents, ("paginación pendiente (next_cursor presente): pedir la página siguiente como *_p2.json" if pag.get("next_cursor") else None)

hechas = 0
for acc_dir in sorted(glob.glob(os.path.join(RAW, "*"))):
    if not os.path.isdir(acc_dir): continue
    aid = os.path.basename(acc_dir); c = C.get(aid, {})
    out = {"account_id": aid, "account_name": c.get("nombre") or aid, "currency": c.get("moneda") or "USD",
           "leido_en": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "campaigns": {}, "adsets": {}, "adsets_daily": [], "madre_campaign_ids": [], "madre_ads": {}, "errores": []}
    grupos = {}
    for f in sorted(glob.glob(os.path.join(acc_dir, "*.*"))):
        base = re.sub(r"\.(json|txt)$", "", os.path.basename(f)); base = re.sub(r"_p\d+$", "", base)
        grupos.setdefault(base, []).append(f)
    for base, files in grupos.items():
        ents_all = []
        for f in files:
            ents, err = leer(f)
            if ents is None: out["errores"].append(f"{base}: {err}"); continue
            if err: out["errores"].append(f"{base}: {err}")
            ents_all += ents
        if base == "adset_daily": out["adsets_daily"] = ents_all; continue
        m = re.match(r"(campaign|adset|ad)_(today|yesterday|last_3d|last_7d|maximum)$", base)
        if not m: out["errores"].append(f"archivo no reconocido: {base}"); continue
        lvl, w = m.groups()
        {"campaign": out["campaigns"], "adset": out["adsets"], "ad": out["madre_ads"]}[lvl][w] = ents_all
    for w in L.VENTANAS:
        for sec in ("campaigns", "adsets"):
            if w not in out[sec]: out["errores"].append(f"falta {sec} {w}")
    if not out["adsets_daily"]: out["errores"].append("falta adset_daily (serie día por día: sin ella no hay racha de ceros)")
    out["madre_campaign_ids"] = sorted({x["id"] for x in out["campaigns"].get("maximum", []) if L.es_madre(x.get("name"), cfg)})
    L.escribir_json(os.path.join(A.dir, "meta", f"{aid}.json"), out); hechas += 1
    n_c = len(out["campaigns"].get("maximum", [])); n_a = len(out["adsets"].get("maximum", []))
    print(f"{aid} {out['account_name']:28} campañas {n_c:3d} conjuntos {n_a:3d} madres {len(out['madre_campaign_ids'])} errores {len(out['errores'])}")
    for e in out["errores"]: print("    ", e)
if not hechas: print(f"No hay carpetas en {RAW}: el subagente de Meta no guardó nada todavía (metodo/fuentes.md § Meta)")
