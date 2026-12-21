# -*- coding: utf-8 -*-
"""Compone los 7 chats de WhatsApp de la prueba social: HTML -> Chrome headless -> PNG 941x1672.

Por qué HTML y no el generador de imágenes: es tipografía plana. Sale con todas las
diacríticas del idioma, el tamaño es exacto (9:16), es gratis, y CONSERVA los errores de
tipeo a propósito que un generador corrige solo.

Uso:
    python render_chats.py --chats chats.py --out ../img --idioma "HOY" "Mensaje"
        --chats    módulo con la lista CHATS (molde: chats.example.py)
        --out      carpeta de salida (default: ./out)
        --assets   carpeta con wallpaper.png y avatarN.png (default: ./assets_chat).
                   Si no existe el wallpaper se dibuja uno liso; si no existe el avatar se
                   dibuja un círculo con la inicial.
        --idioma   dos cadenas: el rótulo de fecha («HOY», «OGGI», «AUJOURD'HUI») y el
                   placeholder del campo de escribir («Mensaje», «Messaggio», «Message»).
                   Van en el idioma del mercado: son lo primero que delata un port.
        --nombre   prefijo de los PNG (default: chat_). Salen chat_01_916.png … chat_07_916.png
"""
import argparse, base64, html, importlib.util, os, shutil, subprocess, sys

W, H = 941, 1672


def chrome():
    for c in [os.environ.get("CHROME_PATH"),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser"),
              shutil.which("chrome")]:
        if c and os.path.exists(c):
            return c
    sys.exit("No encuentro Chrome. Instalalo o exportá CHROME_PATH.")


def b64(p):
    with open(p, "rb") as f:
        return base64.b64encode(f.read()).decode()


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:941px;height:1672px}
body{font-family:"Segoe UI",Roboto,-apple-system,Helvetica,Arial,sans-serif;background:#F4EDE6;overflow:hidden}
.tel{width:941px;height:1672px;display:flex;flex-direction:column;position:relative}
.status{height:70px;flex:0 0 70px;background:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 34px;font-size:29px;font-weight:600;color:#111}
.status .der{display:flex;align-items:center;gap:10px}
.bat{border:2.5px solid #111;border-radius:6px;width:44px;height:23px;position:relative;display:inline-block}
.bat:after{content:"";position:absolute;right:-6px;top:6px;width:3px;height:9px;background:#111;border-radius:0 2px 2px 0}
.bat i{position:absolute;left:2px;top:2px;bottom:2px;background:#111;border-radius:3px;display:block}
.pct{font-size:24px;font-weight:600}
.head{flex:0 0 118px;background:#fff;display:flex;align-items:center;gap:20px;padding:0 28px;border-bottom:1px solid #E6E2DE}
.head .av{width:98px;height:98px;border-radius:50%;object-fit:cover;flex:0 0 98px}
.head .av-ini{width:98px;height:98px;border-radius:50%;flex:0 0 98px;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:600;color:#fff}
.head .txt{flex:1;min-width:0}
.head .nom{font-size:33px;font-weight:700;color:#111;line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.head .est{font-size:24px;color:#7B7B7B;margin-top:3px}
.ic{width:44px;height:44px;stroke:#111;fill:none;stroke-width:2;flex:0 0 auto}
.flecha{width:40px;height:40px;stroke:#111;fill:none;stroke-width:2.6;flex:0 0 auto}
.cuerpo{flex:1;__WALL__padding:26px 26px 0;display:flex;flex-direction:column;gap:22px;overflow:hidden}
.dia{align-self:center;background:#E8E4DF;color:#5C5C5C;font-size:24px;font-weight:600;letter-spacing:.06em;padding:9px 26px;border-radius:10px;margin-bottom:6px}
.b{align-self:flex-start;max-width:74%;background:#FDFCFC;border-radius:16px;border-top-left-radius:4px;padding:18px 22px 16px;box-shadow:0 1px 1px rgba(0,0,0,.10);position:relative}
.b.yo{align-self:flex-end;background:#DCF8C6;border-top-left-radius:16px;border-top-right-radius:4px}
.b p{font-size:31px;line-height:1.34;color:#111;word-wrap:break-word}
.b .h{float:right;font-size:22px;color:#8C8C8C;margin:10px 0 -4px 22px}
.b .h .ck{color:#53BDEB;font-size:20px;margin-left:6px}
.pie{flex:0 0 150px;display:flex;align-items:center;gap:20px;padding:0 26px}
.campo{flex:1;height:92px;background:#fff;border-radius:46px;display:flex;align-items:center;gap:20px;padding:0 30px;box-shadow:0 1px 2px rgba(0,0,0,.10)}
.campo .ph{flex:1;font-size:31px;color:#9A9A9A}
.mic{width:96px;height:96px;border-radius:50%;background:#12A45B;display:flex;align-items:center;justify-content:center;flex:0 0 96px}
.mic svg{width:44px;height:44px;stroke:#fff;fill:none;stroke-width:2}
"""

SVG_FLECHA = ('<svg class="flecha" viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round">'
              '<path d="M19 12H5M11 18l-6-6 6-6"/></svg>')
SVG_VIDEO = ('<svg class="ic" viewBox="0 0 24 24" stroke-linejoin="round"><rect x="2" y="6" width="14" height="12" rx="2.5"/>'
             '<path d="M16 10.5l6-3.5v10l-6-3.5z"/></svg>')
SVG_TEL = ('<svg class="ic" viewBox="0 0 24 24" stroke-linejoin="round"><path d="M6.5 3h3l1.5 4.5-2 1.5a12 12 0 0 0 6 6l1.5-2L21 14.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.2 2 2 0 0 1 6.5 3z"/></svg>')
SVG_CLIP = ('<svg style="width:40px;height:40px;stroke:#8C8C8C;fill:none;stroke-width:2" viewBox="0 0 24 24" stroke-linecap="round">'
            '<path d="M21 11l-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 6"/></svg>')
SVG_CAM = ('<svg style="width:42px;height:42px;stroke:#8C8C8C;fill:none;stroke-width:2" viewBox="0 0 24 24">'
           '<rect x="2.5" y="6.5" width="19" height="13" rx="3"/><circle cx="12" cy="13" r="4"/><path d="M8.5 6.5l1.5-2.5h4l1.5 2.5"/></svg>')
SVG_MIC = ('<svg viewBox="0 0 24 24" stroke-linecap="round"><rect x="9" y="2.5" width="6" height="11.5" rx="3"/>'
           '<path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3.5"/></svg>')
SVG_SENAL = ('<svg style="width:38px;height:28px;fill:#111" viewBox="0 0 24 18"><rect x="0" y="12" width="4" height="6" rx="1"/>'
             '<rect x="6" y="8" width="4" height="10" rx="1"/><rect x="12" y="4" width="4" height="14" rx="1"/><rect x="18" y="0" width="4" height="18" rx="1"/></svg>')
SVG_WIFI = ('<svg style="width:36px;height:28px;stroke:#111;fill:none;stroke-width:2.4" viewBox="0 0 24 18" stroke-linecap="round">'
            '<path d="M2 5.5a15 15 0 0 1 20 0"/><path d="M5.5 9.5a10 10 0 0 1 13 0"/><path d="M9 13.5a5 5 0 0 1 6 0"/>'
            '<circle cx="12" cy="16.5" r="1.2" fill="#111" stroke="none"/></svg>')
COLORES_INI = ["#6C8EBF", "#B07AA1", "#59A14F", "#E15759", "#F28E2B", "#76B7B2", "#9C755F"]


def pagina(c, assets, dia, placeholder, idx):
    pct = c.get("bateria", "")
    ancho_bat = 36 if not pct else max(6, int(36 * int(pct.replace("%", "").strip()) / 100))
    burbujas = []
    for m in c["mensajes"]:
        # (texto, hora) = mensaje del cliente · (texto, hora, "yo") = respuesta de la marca
        yo = len(m) > 2 and m[2] == "yo"
        checks = '<span class="ck">✓✓</span>' if yo else ""
        burbujas.append('<div class="b%s"><p>%s<span class="h">%s%s</span></p></div>'
                        % (" yo" if yo else "", html.escape(m[0]), html.escape(m[1]), checks))
    av_path = os.path.join(assets, c.get("avatar", ""))
    if c.get("avatar") and os.path.exists(av_path):
        av = '<img class="av" src="data:image/png;base64,%s">' % b64(av_path)
    else:
        av = '<div class="av-ini" style="background:%s">%s</div>' % (COLORES_INI[idx % 7], html.escape(c["nombre"][:1]))
    wall_path = os.path.join(assets, "wallpaper.png")
    wall = ("background-image:url(data:image/png;base64,%s);background-size:941px auto;background-repeat:repeat-y;" % b64(wall_path)
            if os.path.exists(wall_path) else "background:#EFE7DE;")
    return """<!doctype html><html><head><meta charset="utf-8">
<style>%s</style></head><body><div class="tel">
  <div class="status"><span>%s</span>
    <span class="der">%s%s<span class="bat"><i style="width:%dpx"></i></span>%s</span></div>
  <div class="head">%s%s
    <div class="txt"><div class="nom">%s</div><div class="est">%s</div></div>%s%s</div>
  <div class="cuerpo"><div class="dia">%s</div>%s</div>
  <div class="pie"><div class="campo"><span class="ph">%s</span>%s%s</div><div class="mic">%s</div></div>
</div></body></html>""" % (
        CSS.replace("__WALL__", wall), html.escape(c["hora"]), SVG_SENAL, SVG_WIFI, ancho_bat,
        ('<span class="pct">%s</span>' % html.escape(pct)) if pct else "",
        SVG_FLECHA, av, html.escape(c["nombre"]), html.escape(c.get("estado", "")), SVG_VIDEO, SVG_TEL,
        html.escape(dia), "".join(burbujas), html.escape(placeholder), SVG_CLIP, SVG_CAM, SVG_MIC)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chats", default="chats.py")
    ap.add_argument("--out", default="out")
    ap.add_argument("--assets", default="assets_chat")
    ap.add_argument("--idioma", nargs=2, default=["HOY", "Mensaje"], metavar=("DIA", "PLACEHOLDER"))
    ap.add_argument("--nombre", default="chat_")
    a = ap.parse_args()

    spec = importlib.util.spec_from_file_location("chats", a.chats)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    chats = mod.CHATS
    os.makedirs(a.out, exist_ok=True)
    trabajo = os.path.join(a.out, "_html_chats")
    shutil.rmtree(trabajo, ignore_errors=True); os.makedirs(trabajo)

    ch = chrome()
    for i, c in enumerate(chats):
        ph = os.path.join(trabajo, "chat%02d.html" % (i + 1))
        with open(ph, "w", encoding="utf-8", newline="\n") as f:
            f.write(pagina(c, a.assets, a.idioma[0], a.idioma[1], i))
        dest = os.path.join(a.out, "%s%02d_916.png" % (a.nombre, i + 1))
        subprocess.run([ch, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=%d,%d" % (W, H),
                        "--screenshot=" + dest, "file:///" + ph.replace("\\", "/")],
                       check=True, capture_output=True)
        print("  %s  %d KB" % (os.path.basename(dest), os.path.getsize(dest) // 1024))
    shutil.rmtree(trabajo, ignore_errors=True)
    print("OK — %d chats en %s (941x1672; normalizar.py los deja en 1080x1920)" % (len(chats), a.out))


if __name__ == "__main__":
    main()
