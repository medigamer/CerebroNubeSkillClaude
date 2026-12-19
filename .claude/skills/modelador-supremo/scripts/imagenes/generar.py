# -*- coding: utf-8 -*-
"""Generador de imágenes con dos carriles: Codex primero (suscripción, USD 0) y APIMART
(gpt-image-2, ≈ USD 0,0085 por imagen) como red de contención.

Política:
  1. Mientras haya cuota de Codex, se usa Codex.
  2. Cuando Codex contesta "You've hit your usage limit", se anota la fecha de reset, ESA imagen
     se rehace por APIMART y el resto de la tanda sigue por APIMART sin volver a golpear Codex.
  3. Pasada la fecha de reset, la primera llamada vuelve a probar Codex sola.
Ambos carriles usan el MISMO modelo (gpt-image-2): la imagen no cambia de calidad.
Sin ninguno de los dos, el script lo dice y deja los prompts para generarlos a mano.

Uso:
    python generar.py --targets _targets.json --all
    python generar.py --targets _targets.json --missing
    python generar.py --targets _targets.json hero_169 e1_11
    python generar.py --prompt-file hero.txt --out C:/ruta/hero.png [--size 1536x1024] [--ref foto.png --ref https://...]
    python generar.py --status | --reset
    JOBS=5  paralelismo (default 4) · IMAGEGEN_FORCE=apimart|codex fuerza un carril · --si confirma el gasto

Imágenes de referencia (misma cara de la experta, banner anterior, maqueta): `--ref <ruta o URL>`,
repetible. En modo --targets, además, un `<slot>.refs.txt` al lado del prompt con una ruta o URL por
renglón. Con referencias la imagen va SIEMPRE por APIMART (se mandan como `image_urls`; una ruta
local viaja como data URI): Codex no las recibe.

Gasto: por APIMART, sin `--si` el script pregunta en consola; si no hay consola (lo corre un
asistente), se niega y pide `--si`, que se agrega recién después de que la persona aprobó el costo.

Los prompts se escriben con la herramienta Write en UTF-8 (nunca con un heredoc de bash: rompe
las diacríticas). Cada <slot>.txt va al lado de _targets.json.
"""
import glob, io, json, os, re, shutil, subprocess, sys, tempfile, threading, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(HERE))
STATE_PATH = os.path.join(HERE, "state.json")
HOME = os.path.expanduser("~")
CODEX = shutil.which("codex.cmd") or shutil.which("codex")
APIMART_BASE = "https://api.apimart.ai/v1"
APIMART_MODEL = os.environ.get("IMAGEGEN_APIMART_MODEL", "gpt-image-2")
COSTO_APIMART = 0.0085

QUOTA_PAT = re.compile(r"hit your usage limit|usage limit reached|rate.?limit exceeded|quota (?:exceeded|exhausted)|purchase more credits", re.I)
RESET_PAT = re.compile(r"try again at\s+([A-Z][a-z]{2})\w*\s+(\d{1,2})\w*,?\s+(\d{4})\s+(\d{1,2}):(\d{2})\s*([AP]M)", re.I)
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
_lock = threading.Lock()
_say = threading.Lock()
APIMART_OK = {"si": False}  # se habilita con --si o con el OK en consola
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def say(m):
    with _say:
        print(m, flush=True)


# ------------------------------------------------------------------ estado
def _load_state():
    try:
        return json.load(io.open(STATE_PATH, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _save_state(st):
    fd, tmp = tempfile.mkstemp(dir=HERE, suffix=".tmp")
    with io.open(fd, "w", encoding="utf-8") as f:
        json.dump(st, f, indent=2)
    os.replace(tmp, STATE_PATH)


def codex_blocked_until():
    u = _load_state().get("codex_blocked_until", 0)
    return u if u > time.time() else 0


def _block_codex(reset_epoch, evidence):
    with _lock:
        st = _load_state()
        if st.get("codex_blocked_until", 0) >= reset_epoch:
            return
        st.update(codex_blocked_until=reset_epoch, detected_at=time.time(), evidence=evidence[:400])
        _save_state(st)
    say("    [router] Codex sin cuota -> APIMART hasta %s" % time.strftime("%Y-%m-%d %H:%M", time.localtime(reset_epoch)))


def _parse_reset(text):
    m = RESET_PAT.search(text)
    if not m:
        return time.time() + 3 * 3600
    mon, day, year, hh, mm, ap = m.groups()
    hh = int(hh) % 12 + (12 if ap.upper() == "PM" else 0)
    try:
        return time.mktime((int(year), MONTHS[mon.title()], int(day), hh, int(mm), 0, 0, 0, -1))
    except (KeyError, ValueError, OverflowError):
        return time.time() + 3 * 3600


# ------------------------------------------------------------------ tamaño
def infer_size(prompt):
    t = prompt[:1500]
    if re.search(r"\b(9\s*[:x]\s*16|4\s*[:x]\s*5|2\s*[:x]\s*3|3\s*[:x]\s*4|1080\s*[x×]\s*1350|1080\s*[x×]\s*1920|1024\s*[x×]\s*1536|1120\s*[x×]\s*1400)\b", t, re.I):
        return "1024x1536"
    if re.search(r"\b(1738\s*[x×]\s*905|1792\s*[x×]\s*928|checkout banner)\b", t, re.I):
        return "1792x928"
    if re.search(r"\b(16\s*[:x]\s*9|3\s*[:x]\s*2|4\s*[:x]\s*3|1920\s*[x×]\s*1080|1536\s*[x×]\s*1024)\b", t, re.I):
        return "1536x1024"
    if re.search(r"\b(vertical|retrato|portrait|verticale)\b", t, re.I):
        return "1024x1536"
    if re.search(r"\b(horizontal|apaisad|landscape|orizzontale)\b", t, re.I):
        return "1536x1024"
    return "1024x1024"


# ------------------------------------------------------------------ Codex
def _gen_codex(prompt, dest, tag):
    if not CODEX:
        return False
    work = os.path.join(tempfile.gettempdir(), "modelador_codex")
    home = os.path.join(work, "home_" + re.sub(r"[^A-Za-z0-9_.-]", "_", tag))
    shutil.rmtree(home, ignore_errors=True)
    os.makedirs(home, exist_ok=True)
    for f in ("auth.json", "config.toml"):
        src = os.path.join(HOME, ".codex", f)
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(home, f))
    env = dict(os.environ, CODEX_HOME=home)
    try:  # la copia de auth.json se borra SIEMPRE, salga o no la imagen
        try:
            p = subprocess.run([CODEX, "exec", "--sandbox", "read-only", "--skip-git-repo-check", "-"],
                               input=prompt.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               env=env, timeout=600)
            out = p.stdout.decode("utf-8", "replace")
        except subprocess.TimeoutExpired:
            return False
        if QUOTA_PAT.search(out):
            _block_codex(_parse_reset(out), out.strip().splitlines()[-1] if out.strip() else "")
            return "QUOTA"
        pngs = glob.glob(os.path.join(home, "generated_images", "*", "*.png"))
        if not pngs:
            return False
        os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
        shutil.copyfile(max(pngs, key=os.path.getmtime), dest)
        return True
    finally:
        shutil.rmtree(home, ignore_errors=True)


# ------------------------------------------------------------------ APIMART
def _apimart_key():
    k = os.environ.get("APIMART_API_KEY")
    if k:
        return k
    try:
        for line in io.open(os.path.join(RAIZ, ".env"), encoding="utf-8"):
            line = line.strip()
            if line.startswith("APIMART_API_KEY"):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    except OSError:
        pass
    return None


def _ref_url(r):
    """URL pública tal cual; ruta local -> data URI (base64)."""
    if re.match(r"(?i)^(https?:|data:)", r):
        return r
    import base64, mimetypes
    mime = mimetypes.guess_type(r)[0] or "image/png"
    return "data:%s;base64,%s" % (mime, base64.b64encode(io.open(r, "rb").read()).decode("ascii"))


def _gen_apimart(prompt, dest, size=None, refs=None):
    import urllib.request, urllib.error
    key = _apimart_key()
    if not key:
        say("    [apimart] falta APIMART_API_KEY (variable de entorno o .env de la skill)")
        return False
    clean = re.sub(r"(?im)^\s*(generate this image|genera(?:me)? esta imagen)\.?\s*$", "", prompt).strip()
    size = size or infer_size(clean)

    def call(path, payload=None):
        req = urllib.request.Request(APIMART_BASE + path,
                                     data=json.dumps(payload).encode("utf-8") if payload is not None else None,
                                     headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
                                     method="POST" if payload is not None else "GET")
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode("utf-8"))

    try:
        payload = {"model": APIMART_MODEL, "prompt": clean, "n": 1, "size": size}
        if refs:
            payload["image_urls"] = [_ref_url(r) for r in refs]
        j = call("/images/generations", payload)
    except (urllib.error.URLError, ValueError, OSError) as e:
        say("    [apimart] error al enviar: %s" % e)
        return False
    d = j.get("data")
    task = (d[0] if isinstance(d, list) and d else d) or {}
    tid = task.get("task_id")
    if not tid:
        say("    [apimart] sin task_id: %s" % json.dumps(j)[:300])
        return False
    for _ in range(90):
        time.sleep(4)
        try:
            t = call("/tasks/" + tid)
        except (urllib.error.URLError, ValueError, OSError):
            continue
        dd = t.get("data") or t
        st = (dd.get("status") or dd.get("state") or "").lower()
        if st in ("completed", "succeeded", "success", "done"):
            m = re.search(r"https?://[^\"\\ ]+?\.(?:png|jpg|jpeg|webp)", json.dumps(dd))
            if not m:
                say("    [apimart] terminada sin URL de imagen")
                return False
            os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
            with urllib.request.urlopen(m.group(0), timeout=180) as r, io.open(dest, "wb") as f:
                shutil.copyfileobj(r, f)
            return True
        if st in ("failed", "error", "cancelled"):
            say("    [apimart] tarea fallida: %s" % json.dumps(dd)[:300])
            return False
    say("    [apimart] timeout esperando la tarea")
    return False


# ------------------------------------------------------------------ router
def generate(prompt, dest, size=None, tag=None, refs=None):
    tag = tag or os.path.splitext(os.path.basename(dest))[0]
    force = (os.environ.get("IMAGEGEN_FORCE") or "").lower()
    if not refs and force != "apimart" and not codex_blocked_until():
        r = _gen_codex(prompt, dest, tag)
        if r is True:
            return "codex"
        if r != "QUOTA" and force == "codex":
            return None
    if force == "codex":
        return None
    if not APIMART_OK["si"]:  # Codex falló o no alcanza: APIMART cuesta y nadie lo aprobó
        say("    [apimart] %s: iría por APIMART (≈ USD %.4f) sin aprobación. Repetí con --si cuando la persona apruebe el costo." % (tag, COSTO_APIMART))
        return None
    return "apimart" if _gen_apimart(prompt, dest, size, refs) else None


def _status():
    until = codex_blocked_until()
    if not CODEX and not _apimart_key():
        say("carril activo : NINGUNO — ni Codex ni APIMART_API_KEY. Los prompts quedan para generar a mano.")
    elif until or not CODEX:
        say("carril activo : APIMART (USD %.4f/imagen)" % COSTO_APIMART)
        if until:
            say("Codex vuelve  : %s" % time.strftime("%Y-%m-%d %H:%M", time.localtime(until)))
    else:
        say("carril activo : CODEX (cuota disponible, USD 0)")
        say("fallback      : APIMART %s automático al agotarse" % (APIMART_MODEL if _apimart_key() else "(sin llave: no hay fallback)"))


def main(argv):
    if "--status" in argv:
        _status(); return 0
    if "--reset" in argv:
        _save_state({}); say("estado borrado: la próxima llamada vuelve a probar Codex"); return 0
    size = argv[argv.index("--size") + 1] if "--size" in argv else None
    refs = [argv[i + 1] for i, x in enumerate(argv) if x == "--ref" and i + 1 < len(argv)]

    force = (os.environ.get("IMAGEGEN_FORCE") or "").lower()
    APIMART_OK["si"] = "--si" in argv

    def gasto_ok(n, por_apimart):
        if APIMART_OK["si"] or not (por_apimart or force == "apimart"):
            return True  # sin --si, si Codex falla después, generate() frena antes de gastar
        est = n * COSTO_APIMART
        if not sys.stdin.isatty():
            say("%d imágenes por APIMART ~ USD %.3f. Sin consola para preguntar: confirmá el costo con la persona y repetí con --si." % (n, est))
            return False
        try:
            ok = input("%d imágenes por APIMART ~ USD %.3f. ¿Seguir? [s/N] " % (n, est)).strip().lower() in ("s", "si", "sí", "y")
        except EOFError:
            say("\nSin consola para preguntar: confirmá el costo con la persona y repetí con --si.")
            ok = False
        APIMART_OK["si"] = ok
        return ok

    if "--prompt-file" in argv or "--prompt" in argv:
        prompt = (io.open(argv[argv.index("--prompt-file") + 1], encoding="utf-8").read()
                  if "--prompt-file" in argv else argv[argv.index("--prompt") + 1])
        out = argv[argv.index("--out") + 1]
        if not gasto_ok(1, bool(refs) or codex_blocked_until() or not CODEX):
            say("cancelado"); return 1
        via = generate(prompt, out, size, refs=refs)
        say(("OK  %s  via %s" % (out, via)) if via else ("FALLO  %s" % out))
        return 0 if via else 1

    if "--targets" not in argv:
        say(__doc__); return 2
    tpath = os.path.abspath(argv[argv.index("--targets") + 1])
    base = os.path.dirname(tpath)
    targets = json.load(io.open(tpath, encoding="utf-8"))
    consumidos = {tpath, argv[argv.index("--targets") + 1], size, *refs}
    rest = [x for x in argv if not x.startswith("--") and x not in consumidos]
    if "--all" in argv:
        names = sorted(targets)
    elif "--missing" in argv:
        names = [n for n in sorted(targets) if not os.path.exists(targets[n])]
    else:
        names = rest
    if not names:
        say("nada que generar"); return 0

    _status()
    if not CODEX and not _apimart_key():
        return 1
    con_refs = bool(refs) or any(os.path.exists(os.path.join(base, n + ".refs.txt")) for n in names)
    if not gasto_ok(len(names), con_refs or codex_blocked_until() or not CODEX):
        say("cancelado"); return 1

    jobs = int(os.environ.get("JOBS", "4"))
    say("generando %d imágenes, %d en paralelo\n" % (len(names), jobs))
    counts = {"codex": 0, "apimart": 0, "fallo": 0}

    def one(name):
        ppath = os.path.join(base, name + ".txt")
        if not os.path.exists(ppath):
            say("FALTA PROMPT  %s" % name); counts["fallo"] += 1; return
        prompt = io.open(ppath, encoding="utf-8").read()
        rpath = os.path.join(base, name + ".refs.txt")
        mis_refs = list(refs)
        if os.path.exists(rpath):
            for l in io.open(rpath, encoding="utf-8-sig"):
                l = l.strip()
                if l:
                    mis_refs.append(l if re.match(r"(?i)^(https?:|data:)", l) or os.path.isabs(l)
                                    else os.path.join(base, l))
        tam = size or ("1792x928" if name.startswith("banner_checkout") else None)
        say(">>> %s" % name)
        via = generate(prompt, targets[name], tam, tag=name, refs=mis_refs)
        if via:
            counts[via] += 1
            say("OK  %-24s %6d KB  via %s" % (name, os.path.getsize(targets[name]) // 1024, via))
        else:
            counts["fallo"] += 1
            say("!!! SIN IMAGEN  %s" % name)

    with ThreadPoolExecutor(max_workers=jobs) as ex:
        list(ex.map(one, names))
    say("\n=== FIN === %d por Codex (USD 0) | %d por APIMART (USD %.3f) | %d fallidas"
        % (counts["codex"], counts["apimart"], counts["apimart"] * COSTO_APIMART, counts["fallo"]))
    return 0 if counts["fallo"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
