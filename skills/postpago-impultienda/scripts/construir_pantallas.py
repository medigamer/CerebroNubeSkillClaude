# -*- coding: utf-8 -*-
"""Genera las pantallas del post-pago (upsells y downsells) a partir de las plantillas de ../templates.

Uso:   python3 construir_pantallas.py config.json [--out carpeta]
Salida: <out>/<prefijo>_u1.html, u2, u3        (upsells)
        <out>/<prefijo>_u1a.html, u1b, ...     (downsells: a = el primero, b = el segundo)

Un config.json = un idioma. Para otro idioma, copiar el config, traducirlo y cambiar "prefijo".
Mirar config.ejemplo.json: cada campo está ahí con un producto ficticio.
Todo reemplazo exige que el texto original exista en la plantilla: si falla, la plantilla cambió.
Python 3.8+, sin dependencias.
"""
import json, os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(BASE, "..", "templates")


def leer(nombre):
    with open(os.path.join(TPL, nombre), encoding="utf-8") as f:
        return f.read()


def sub(s, viejo, nuevo, n=1):
    assert viejo in s, "no se encontró en la plantilla: " + viejo[:70]
    return s.replace(viejo, nuevo, n)


def sub_re(s, patron, nuevo, n=1):
    assert re.search(patron, s, flags=re.S), "no se encontró (regex): " + patron[:70]
    return re.sub(patron, lambda m: nuevo, s, count=n, flags=re.S)


def paleta(s, pares, exigir=True):
    for viejo, nuevo in pares.items():
        if exigir:
            assert viejo in s, "color de la paleta que no está en la plantilla: " + viejo
        s = s.replace(viejo, nuevo)
    return s


def pasos(s, T):
    # etiquetas de la barra de progreso (Pedido · Pago · Tu regalo · Acceso)
    for viejo, nuevo in zip(("Pedido", "Pago", "Tu regalo", "Acceso"), T["pasos"]):
        s = sub(s, '<span class="oto__step-lbl">%s</span>' % viejo, '<span class="oto__step-lbl">%s</span>' % nuevo)
    return sub(s, 'aria-label="Progreso de tu pedido"', 'aria-label="%s"' % T["pasos"][0])


def marca(s, M):
    s = sub(s, '<div class="oto__wordmark">Tu<span>Marca</span></div>', '<div class="oto__wordmark">%s</div>' % M["wordmark"])
    return sub(s, "✦ Comer sano, sin complicarte ✦", M["lema"])


def trust_html(lista):
    return "".join("<li>%s</li>" % x for x in lista)


EXTRA_CSS = (".oto__ex{font-size:14.5px;line-height:1.6;color:var(--soft);margin:0 0 14px;text-align:left}"
             ".oto__ex b{color:#fff}.oto__scar{font-size:13px;line-height:1.5;color:var(--soft);text-align:center;margin:0 0 16px}"
             ".oto__scar b{color:#fff}.oto__gift{background:rgba(255,255,255,.06);border:1px solid var(--lila);"
             "border-radius:12px;padding:10px 12px 10px 30px !important;margin-top:6px}")


# ------------------------------------------------------------------ upsell con texto
def upsell_texto(cfg, k, T_sin):
    M, TX, U = cfg["marca"], cfg["textos"], cfg["upsells"][k]
    head = "\n".join(re.findall(r'<link[^>]+>', T_sin)[:3])
    css = re.search(r"<style>.*?</style>", T_sin, flags=re.S).group(0)
    css = paleta(css, cfg.get("paleta_upsell", {}))
    css = css.replace("</style>", EXTRA_CSS + "</style>")
    s = TX["pasos"]
    items = "".join("<li>%s</li>" % x for x in U["items"]) + '<li class="oto__gift"><b>%s</b> %s</li>' % (TX["regalo"], U["regalo"])
    return """%s
<div class="oto" id="oto">
  <div class="oto__topbar"><div class="oto__wordmark">%s</div><div class="oto__wordrule">%s</div></div>
  <div class="oto__steps" aria-label="%s">
    <div class="oto__step is-done"><span class="oto__step-dot">🛒</span><span class="oto__step-lbl">%s</span></div><i class="oto__step-line is-done"></i>
    <div class="oto__step is-done"><span class="oto__step-dot">💳</span><span class="oto__step-lbl">%s</span></div><i class="oto__step-line is-done"></i>
    <div class="oto__step is-now"><span class="oto__step-dot">🎁</span><span class="oto__step-lbl">%s</span></div><i class="oto__step-line"></i>
    <div class="oto__step"><span class="oto__step-dot">2</span><span class="oto__step-lbl">&nbsp;</span></div><i class="oto__step-line"></i>
    <div class="oto__step"><span class="oto__step-dot">3</span><span class="oto__step-lbl">&nbsp;</span></div><i class="oto__step-line"></i>
    <div class="oto__step"><span class="oto__step-dot">4</span><span class="oto__step-lbl">&nbsp;</span></div><i class="oto__step-line"></i>
    <div class="oto__step"><span class="oto__step-dot">🔓</span><span class="oto__step-lbl">%s</span></div>
  </div>
  <div class="oto__stage">
    <div class="oto__alert">
      <span class="oto__alert-tag"><span class="oto__alert-pulse"></span> %s</span>
      <h1 class="oto__h1">%s</h1>
      <p class="oto__sub">%s</p>
    </div>
    <div class="oto__prod">
      <img src="{product-image}" alt="%s" onerror="this.style.display='none'">
      <h2 class="oto__prod-t">%s</h2>
      <p class="oto__prod-s">%s</p>
      <p class="oto__ex">%s</p>
      <ul class="oto__prod-list">%s</ul>
    </div>
    <div class="oto__ctawrap is-in" id="otoCtaWrap">
      <p class="oto__scar">%s</p>
      <div class="oto__price"><span class="oto__price-old">%s %s</span><span class="oto__price-now">{price}</span><span class="oto__price-tag">%s</span></div>
      <button class="oto__yes" type="button" data-pp-accept><b>%s</b><small>%s</small></button>
      <p class="oto__scar" style="margin:14px 0 0">%s</p>
      <ul class="oto__trust">%s</ul>
      <button class="oto__no" type="button" data-pp-decline>%s</button>
    </div>
  </div>
</div>
%s
""" % (head, M["wordmark"], M["lema"], s[0], s[0], s[1], s[2], s[3], TX["etiqueta"], U["h1"], U["sub"], U["nombre"],
       U["nombre"], U["subt"], U["ex"], items, TX["escasez"], TX["valor_total"], U["valor"], TX["pago_unico"],
       U["cta"], U["cta2"], TX["una_vez"], trust_html(TX["garantias"]), U["no"], css)


# ------------------------------------------------------------------ upsell con VSL / BCL (video)
def upsell_vsl(cfg, k, T_vsl):
    M, TX, U = cfg["marca"], cfg["textos"], cfg["upsells"][k]
    V = U["vsl"]
    s = T_vsl
    s = re.sub(r"^<!--.*?-->\n", "", s, count=1, flags=re.S)
    s = marca(s, M)
    s = pasos(s, TX)
    s = sub(s, "</span> Procesando</span>", "</span> %s</span>" % TX["etiqueta"])
    s = sub(s, "⚠️ No cierres esta página<br><em>estamos creando tu cuenta</em>", U["h1"])
    s = sub_re(s, r'<p class="oto__sub">.*?</p>', '<p class="oto__sub">%s</p>' % U["sub"])
    s = sub(s, "<span>👇</span> Mira esto antes de entrar <span>👇</span>", "<span>👇</span> %s <span>👇</span>" % TX["mira_video"])
    s = sub(s, "Sigue mirando para desbloquear tu acceso", TX["sigue_mirando"])
    embed = V.get("embed_html", "").strip()
    if embed:
        s = sub_re(s, r"<!-- ✏️ VTURB.*?<!-- /VTURB -->", '<div class="oto__vslwrap">%s</div>' % embed)
    else:
        print("  AVISO %s: falta vsl.embed_html (queda el marcador de VTurb de la plantilla)" % k)
    vid = V.get("vid", "")
    if vid:
        s = s.replace("vid-XXXXXXXXXXXXXXXXXXXXXXXX", vid)
    s = sub(s, '<span class="oto__price-old">{compare}</span>', '<span class="oto__price-old">%s %s</span>' % (TX["valor_total"], U["valor"]))
    s = sub(s, ">Pago único</span>", ">%s</span>" % TX["pago_unico"])
    s = sub_re(s, r"<b>Sí, quiero mi Plan de 30 Días →</b>\s*<small>.*?</small>", "<b>%s</b>\n        <small>%s</small>" % (U["cta"], U["cta2"]))
    s = sub_re(s, r'<ul class="oto__trust">.*?</ul>', '<ul class="oto__trust">%s</ul>' % trust_html(TX["garantias"]))
    s = sub(s, "No, gracias, prefiero seguir pensando qué cocinar cada día", U["no"])
    s = sub(s, "var CTA_DELAY_SEC = 0;", "var CTA_DELAY_SEC = %d;" % int(V.get("cta_delay_seg", 0)))
    s = sub(s, "var MEMO     = 'tumarca_oto1_cta';", "var MEMO     = '%s';" % V.get("memo", "oto%s_cta" % k[1:]))
    if int(V.get("cta_delay_seg", 0)) == 0:
        print("  AVISO %s: cta_delay_seg = 0 (modo prueba: el botón sale al instante). Ponelo en el segundo en que el video dice el precio." % k)
    return paleta(s, cfg.get("paleta_upsell", {}), exigir=False)


# ------------------------------------------------------------------ downsell tragamonedas
def ds_maquina(cfg, k, w, T_maq):
    TX, D, U = cfg["textos"]["ds"], cfg["downsells"][k], cfg["upsells"][k]
    d = D[w]
    p = int(d["pct"])
    d1, d2 = str(p)[0], str(p)[1]
    fill = lambda t: t.replace("{p}", str(p))
    s = re.sub(r"^<!--.*?-->\n", "", T_maq, count=1, flags=re.S)
    s = paleta(s, cfg.get("paleta_downsell", {}))
    s = sub(s, "🥗 UNA ÚLTIMA COSA", TX["ok"])
    s = sub(s, "Espera, {first-name}. <em>Tu mes de comidas sanas ya está armado.</em>", fill(d["h1"]))
    s = sub(s, '<p class="lead">Si no lo necesitas, sin problema: no te lo vuelvo a ofrecer.</p>', '<p class="lead">%s</p>' % fill(d["l1"]))
    s = sub_re(s, r'<p class="lead">Pero si fue.*?</p>', '<p class="lead">%s</p>' % fill(d["l2"]))
    s = sub_re(s, r'<p class="lead">En la cocina hay.*?</p>', '<p class="lead">%s</p>' % fill(d["l3"]))
    s = sub(s, "▮ LA MÁQUINA DE LA COCINA ▮", TX["kick"])
    s = sub(s, "★ COCINA DE LA SUERTE ★", TX["cartel"])
    s = sub(s, "UN SOLO INTENTO: HOY", TX["intento"])
    s = sub(s, "PREMIO · N.º 50", TX["premio"].format(p=p))
    s = sub(s, "Tirar la palanca</button>", TX["palanca"] + "</button>")
    s = sub(s, 'aria-label="Tirar la palanca"', 'aria-label="%s"' % TX["palanca"])
    s = sub(s, "Un solo intento. Adentro está el descuento que te guardé.", TX["nota"])
    s = sub(s, "🎰 ¡JACKPOT!", TX["gano"])
    s = sub(s, "<b>50% OFF</b>", "<b>%s</b>" % TX["off"].format(p=p))
    s = sub(s, "El descuento que te guardé. Vale solo en esta pantalla.", TX["gtxt"])
    s = sub(s, 'alt="Plan Saludable de 30 Días"', 'alt="%s"' % U["nombre"])
    s = sub(s, '<h2 class="nom">Plan Saludable de 30 Días</h2>', '<h2 class="nom">%s</h2>' % U["nombre"])
    s = sub(s, "Ahorras {savings}", TX["ahorras"])
    s = sub(s, "<b>🥗 Quiero mi plan de 30 días</b><small>Sumar el Plan Saludable de 30 Días con 50% OFF</small>",
            "<b>%s</b><small>%s</small>" % (D["cta"], D["cta2"]))
    s = sub_re(s, r'<ul class="pie">.*?</ul>', '<ul class="pie">%s</ul>' % trust_html(D["pie"] + [TX["garantia"]]))
    s = sub(s, "⏳ Este precio queda en esta pantalla por {timer}", TX["timer"])
    s = sub(s, "No, gracias, sigo sin plan", D["no"])
    s = sub(s, "OBJ=['5','0','%']", "OBJ=['%s','%s','%%']" % (d1, d2))
    s = sub(s, "'Probando combinación…'", "'%s'" % TX["probando"])
    s = sub(s, "'¡Abierto!'", "'%s'" % TX["abierto"])
    s = sub(s, "/Espera, (\\{first-name\\})?\\./,'Espera.'", "/%s, (\\{first-name\\})?\\./,'%s.'" % (TX["espera"], TX["espera"]))
    return s


# ------------------------------------------------------------------ downsell ruleta
def ds_ruleta(cfg, k, w, T_rul):
    M, TX, D, U = cfg["marca"], cfg["textos"]["ds"], cfg["downsells"][k], cfg["upsells"][k]
    d = D[w]
    p = int(d["pct"])
    fill = lambda t: t.replace("{p}", str(p))
    otros = d.get("ruleta_otros") or [max(1, round(p * f)) for f in (.2, .5, .1, .3, .6, .4, .8)]
    assert len(otros) == 7 and all(o < p for o in otros), "la ruleta: 7 premios más bajos que el ganador (el ganador es el máximo)"
    nums = otros[:3] + [p] + otros[3:]
    s = re.sub(r"^<!--.*?-->\n", "", T_rul, count=1, flags=re.S)
    s = paleta(s, cfg.get("paleta_upsell", {}), exigir=False)
    s = marca(s, M)
    s = sub(s, "Espera un segundo.<br><em>No dejes que el precio decida por ti.</em>", fill(d["h1"]))
    leads = re.findall(r'<p class="ds__lead">.*?</p>', s, flags=re.S)
    assert len(leads) == 2
    s = s.replace(leads[0], '<p class="ds__lead">%s</p>' % fill(d["l1"]), 1).replace(leads[1], '<p class="ds__lead">%s</p>' % fill(d["l2"]), 1)
    s = sub(s, 'alt="Plan Saludable de 30 Días"', 'alt="%s"' % U["nombre"])
    s = sub(s, "Nunca hice esto antes", TX["gancho_top"])
    s = sub(s, "Un solo giro.<br>Lo que salga, <em>te lo quedas</em>.", TX["gancho_big"])
    it = iter(nums)
    s = re.sub(r'(<span style="top:-115px">)\d+%(</span>)', lambda m: "%s%d%%%s" % (m.group(1), next(it), m.group(2)), s)
    s = sub(s, '<div class="ds__hub">🥗</div>', '<div class="ds__hub">%s</div>' % TX["hub"])
    s = sub(s, "Girar la ruleta</button>", TX["girar"] + "</button>")
    s = sub(s, "'Girando…'", "'%s'" % TX["girando"])
    s = sub(s, "'¡Listo!'", "'%s'" % TX["listo"])
    s = sub(s, "🎉 ¡Te tocó!", TX["gano"])
    s = sub(s, '<div class="ds__won-big">50% OFF</div>', '<div class="ds__won-big">%s</div>' % TX["off"].format(p=p))
    s = sub_re(s, r'<p class="ds__won-txt">.*?</p>', '<p class="ds__won-txt">%s</p>' % TX["gtxt"])
    s = sub(s, ">Pago único</span>", ">%s</span>" % cfg["textos"]["pago_unico"])
    s = sub_re(s, r"<b>Sí, quiero mi plan por \{price\} →</b>\s*<small>.*?</small>", "<b>%s</b>\n        <small>%s</small>" % (D["cta"], fill(D["cta2"])))
    s = sub_re(s, r'<ul class="oto__trust">.*?</ul>', '<ul class="oto__trust">%s</ul>' % trust_html(cfg["textos"]["garantias"]))
    s = sub(s, "No, gracias, sigo improvisando mis comidas", D["no"])
    assert "var WIN_INDEX = 3;" in s  # la ganadora es siempre la 4.ª porción (posición 3)
    return s


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    ruta = os.path.abspath(args[0])
    with open(ruta, encoding="utf-8") as f:
        cfg = json.load(f)
    out = os.path.join(os.path.dirname(ruta), "out")
    if "--out" in sys.argv:
        out = os.path.abspath(sys.argv[sys.argv.index("--out") + 1])
    os.makedirs(out, exist_ok=True)
    pre = cfg.get("prefijo", "pantalla")
    T_sin, T_vsl = leer("postcompra-sin-vsl.html"), leer("postcompra-con-vsl.html")
    T_maq, T_rul = leer("downsell-maquina.html"), leer("downsell-ruleta.html")
    n = 0
    for k in sorted(cfg["upsells"]):
        U = cfg["upsells"][k]
        html = upsell_vsl(cfg, k, T_vsl) if U.get("vsl") else upsell_texto(cfg, k, T_sin)
        guardar(out, "%s_%s.html" % (pre, k), html); n += 1
    for k in sorted(cfg.get("downsells", {})):
        tipo = cfg["downsells"][k].get("tipo", cfg.get("downsell_tipo", "maquina"))
        for w in ("a", "b"):
            html = ds_ruleta(cfg, k, w, T_rul) if tipo == "ruleta" else ds_maquina(cfg, k, w, T_maq)
            guardar(out, "%s_%s%s.html" % (pre, k, w), html); n += 1
    print("%d pantallas en %s" % (n, out))


def guardar(out, nombre, html):
    for rastro in ("Plan Saludable", "Recetas Saludables", "Tu<span>Marca", "TuMarca"):
        assert rastro not in html, "quedó texto de ejemplo de la plantilla (%s) en %s" % (rastro, nombre)
    assert "data-pp-accept" in html and "data-pp-decline" in html, nombre
    with open(os.path.join(out, nombre), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    main()
