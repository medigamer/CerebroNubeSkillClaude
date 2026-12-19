# -*- coding: utf-8 -*-
"""lib_norm.py — normalización común de los volcados (Meta, ventas) y mapa campaña → producto:mercado.

Todo lo que depende del usuario sale de la config (investigador-supremo.json): cuentas y su moneda, alias de
productos, umbrales. Nada acá conoce a un negocio en particular.
"""
import json, re, glob, os, sys, io, datetime, unicodedata

if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

VENTANAS = ("today", "yesterday", "last_3d", "last_7d", "maximum")

# tipo de cambio fijo aproximado → USD (sirve para decidir, no para contabilidad). La config puede pisarlo por cuenta.
FX = {"USD": 1, "EUR": 1.08, "BOB": 1 / 12.3, "BRL": 0.18, "ILS": 0.27, "TRY": 0.024, "CZK": 0.043, "RON": 0.21, "HUF": 0.0027,
      "BGN": 0.55, "MDL": 0.056, "PLN": 0.25, "SEK": 0.095, "NOK": 0.093, "DKK": 0.145, "GBP": 1.27, "JPY": 0.0066, "ARS": 0.0008,
      "MXN": 0.05, "CHF": 1.12, "UAH": 0.024, "COP": 0.00024, "PEN": 0.27, "CLP": 0.0011, "CAD": 0.72, "AUD": 0.65, "INR": 0.012,
      "HKD": 0.128, "RSD": 0.0093, "ALL": 0.0118, "KRW": 0.00072, "MKD": 0.0176}

# ---------- config ----------
DEFAULT_UMBRALES = {
    "piso_gasto": 2.0,            # USD: nada se juzga por debajo (salvo catástrofe)
    "dia_juicio": 4,              # desde este día de vida un conjunto con ventas se juzga por ROAS real
    "roas_mantener": 1.9,         # ≥ se mantiene
    "roas_descartar": 1.5,        # producto × mercado ≤ → descartar
    "presupuesto_base": 7.0,      # USD/día por conjunto; por encima = surfeado
    "ctr_min": 1.8, "cpc_max": 0.55, "cpc_roto": 1.0, "cpm_catastrofico": 60.0, "ic_lpv_min": 0.25,
    "madre_horas": 48, "madre_sube": 1.3, "madre_baja": 0.7, "madre_roas_sube": 2.0, "madre_corte_temprano": 0.7,
    "madre_ventas_poda": 50, "madre_poda_share": 0.10,   # anuncio con ≥ 10 % del gasto y sin vender → candidato a podar
    "techo_sin_venta_pct_precio": 0.5,
    "gasto_min_hoy": 3.0,         # USD: hoy cuenta como «día sin venta» recién cuando gastó esto (el corte suele ser a la mañana)
}

def cargar_config(ruta=None):
    ruta = ruta or os.environ.get("INVESTIGADOR_CONFIG") or "investigador-supremo.json"
    if not os.path.exists(ruta):
        raise SystemExit(f"No existe la config {ruta}: hacé el onboarding (SKILL.md § Primera vez) o pasá --config")
    cfg = json.load(open(ruta, encoding="utf-8"))
    u = dict(DEFAULT_UMBRALES); u.update(cfg.get("umbrales") or {}); cfg["umbrales"] = u
    cfg.setdefault("cuentas", []); cfg.setdefault("productos", {}); cfg.setdefault("fuentes", {})
    cfg.setdefault("madre_patron", ["CBO MADRE", "1-1-"])
    cfg["_ruta"] = ruta
    return cfg

def cuentas_por_id(cfg):
    return {str(c["id"]): c for c in cfg["cuentas"]}

def fx_cuenta(cfg, account_id, moneda=None):
    c = cuentas_por_id(cfg).get(str(account_id), {})
    if c.get("fx_usd"):  # unidades de moneda local por USD
        return 1.0 / float(c["fx_usd"])
    return FX.get((moneda or c.get("moneda") or "USD").upper(), 1.0)

# ---------- números ----------
def num(v):
    """'$3,38 USD' / '2,63%' / 'Bs1.234,56' / {'value': '3.2'} / 12.3 / None -> float"""
    if v is None: return 0.0
    if isinstance(v, bool): return float(v)
    if isinstance(v, (int, float)): return float(v)
    if isinstance(v, dict):
        for k in ("value", "amount"):
            if k in v: return num(v[k])
        return 0.0
    if isinstance(v, list): return sum(num(x) for x in v)
    s = str(v).strip()
    if not s: return 0.0
    s = re.sub(r"[^\d,.\-]", "", s)
    if not s or s in ("-", ".", ","): return 0.0
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."): s = s.replace(".", "").replace(",", ".")
        else: s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".") if re.search(r",\d{1,2}$", s) else s.replace(",", "")
    try: return float(s)
    except ValueError: return 0.0

def norm(s):
    s = unicodedata.normalize("NFD", str(s or "").replace("İ", "I").replace("ı", "i"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn").upper().strip()

def last_id(s):
    """último token numérico largo de un texto (UTM «NOMBRE 120253863310610310» → id)."""
    m = re.search(r"(\d{10,})\s*$", str(s or ""))
    return m.group(1) if m else ""

def dia_negocio(cfg, cuando=None):
    """fecha YYYY-MM-DD del «día de negocio» según utc_offset de la config (default -4)."""
    off = float(cfg.get("utc_offset", -4))
    t = cuando or datetime.datetime.now(datetime.timezone.utc)
    return (t + datetime.timedelta(hours=off)).strftime("%Y-%m-%d")

def dias_antes(d, n):
    return (datetime.date.fromisoformat(d) - datetime.timedelta(days=n)).isoformat()

# ---------- Meta ----------
def ent(e, fx):
    """entidad cruda del conector de Meta -> dict normalizado en USD"""
    g = e.get
    def monto(k): return num(g(k)) * fx
    return {
        "id": str(e.get("id")), "name": e.get("name") or "", "status": e.get("effective_status") or e.get("status") or "",
        "campaign_id": str(e.get("campaign_id") or ""), "campaign_name": e.get("campaign_name") or "",
        "adset_id": str(e.get("adset_id") or ""),
        "daily_budget": monto("daily_budget") if g("daily_budget") not in (None, "") else None,
        "bid_strategy": e.get("bid_strategy"), "created": (e.get("created_time") or "")[:10], "start": (e.get("start_time") or "")[:10],
        "created_full": e.get("created_time") or "", "start_full": e.get("start_time") or "",
        "gasto": monto("amount_spent"), "imp": num(g("impressions")), "clics": num(g("clicks")),
        "cpm": monto("cpm"), "ctr": num(g("ctr")), "cpc": monto("cpc"),
        "lpv": num(g("landing_page_view")), "ic": num(g("omni_initiated_checkout")),
        "px_v": num(g("offsite_conversion_fb_pixel_purchase")), "px_i": monto("offsite_conversion_fb_pixel_purchase_values"),
        "px_roas": num(g("purchase_roas")),
        "date_start": e.get("date_start"), "date_stop": e.get("date_stop"),
    }

def es_madre(nombre, cfg):
    n = norm(nombre)
    return any(norm(p) in n for p in cfg.get("madre_patron", []))

def load_meta(cfg, carpeta):
    """lee <carpeta>/meta/<account_id>.json (armados por meta_armar.py) -> {account_id: {...}}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(carpeta, "meta", "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        if "campaigns" not in d: continue
        aid = str(d["account_id"]); fx = fx_cuenta(cfg, aid, d.get("currency"))
        acc = {"id": aid, "name": d.get("account_name") or cuentas_por_id(cfg).get(aid, {}).get("nombre") or aid, "cur": d.get("currency"),
               "fx": fx, "campaigns": {}, "adsets": {}, "adsets_daily": [], "madre_ads": {}, "errores": d.get("errores", [])}
        for w, lst in (d.get("campaigns") or {}).items(): acc["campaigns"][w] = [ent(e, fx) for e in (lst or [])]
        for w, lst in (d.get("adsets") or {}).items(): acc["adsets"][w] = [ent(e, fx) for e in (lst or [])]
        acc["adsets_daily"] = [ent(e, fx) for e in (d.get("adsets_daily") or [])]
        for w, lst in (d.get("madre_ads") or {}).items(): acc["madre_ads"][w] = [ent(e, fx) for e in (lst or [])]
        out[aid] = acc
    return out

# ---------- producto × mercado ----------
IDIOMA_BASE = [
    (r"\b(NORUEGO|NORUEGA|NO)\b", "no"), (r"\b(MALTA|MALTES|MT)\b", "mt"), (r"\b(CROATA|CROACIA|HR)\b", "hr"),
    (r"\b(SUECO|SUECIA|SWE|SE)\b", "se"), (r"\b(NEERLANDES|HOLANDA|PAISES BAJOS|NL)\b", "nl"), (r"\b(UCRANIANO|UCRANIA|UA)\b", "ua"),
    (r"\b(BULGARO|BULGARIA|BG)\b", "bg"), (r"\b(ISRAEL|HEBREO|ISR|IL|HE)\b", "he"), (r"\b(HUNGARO|HUNGRIA|HU)\b", "hu"),
    (r"\b(MOLDAVIA|MOLDOVA|MD)\b", "md"), (r"\b(ITALIANO|ITALIA|IT)\b", "it"), (r"\b(RUMANO|RUMANIA|RO|ROMANIA|RUM)\b", "ro"),
    (r"\b(CHECO|CZ|CHEQUIA)\b", "cz"), (r"\b(ESLOVACO|ESLOVAQUIA|SVK|SK)\b", "sk"), (r"\b(TURCO|TURQUIA|TR)\b", "tr"),
    (r"\b(IRLANDA|IE)\b", "ie"), (r"\b(GRIEGO|GRECIA|GRE|GR|EL)\b", "gr"), (r"\b(FRANCES|FRANCIA|FR|FRA)\b", "fr"),
    (r"\b(PORTUGUES|PORTUGAL|PT)\b", "pt"), (r"\b(JAPON|JP|JA)\b", "jp"), (r"\b(ALEMAN|ALEMANIA|DE)\b", "de"),
    (r"\b(POLACO|POLONIA|PL)\b", "pl"), (r"\b(BRASIL|BR)\b", "br"), (r"\b(MEXICO|MX)\b", "mx"), (r"\b(ARGENTINA|AR)\b", "ar"),
    (r"\b(COLOMBIA|CO)\b", "co"), (r"\b(CHILE|CL)\b", "cl"), (r"\b(PERU|PE)\b", "pe"), (r"\b(ESPANOL|ESPANA|ES)\b", "es"),
    (r"\b(INGLES|EN|US|USA|UK)\b", "en"),
]

def mapear(nombre, cfg):
    """nombre de campaña -> (slug producto | None, código mercado | None) usando alias de la config."""
    n = norm(nombre); P = cfg.get("productos") or {}
    slug = None
    for k, s in (P.get("alias") or []):
        if norm(k) in n: slug = s; break
    code = None
    for rx, c in (P.get("idiomas_extra") or []) + IDIOMA_BASE:
        if re.search(rx, n): code = c; break
    for s_slug, de, a in (P.get("reasignar") or []):   # p.ej. ["curso-x", "md", "ro"]
        if slug == s_slug and code == de: code = a
    return slug, code

def key(nombre, cfg):
    s, c = mapear(nombre, cfg)
    return f"{s or 'sin-producto'}:{c or '??'}"

def ventas_norm(carpeta):
    """lee <carpeta>/ventas/normalizado.json (lo escribe ventas.py)."""
    p = os.path.join(carpeta, "ventas", "normalizado.json")
    if not os.path.exists(p): return {"filas": [], "fuentes": [], "notas": []}
    return json.load(open(p, encoding="utf-8"))

def escribir_json(ruta, obj):
    if os.path.dirname(ruta): os.makedirs(os.path.dirname(ruta), exist_ok=True)
    tmp = ruta + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f: json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ruta)
