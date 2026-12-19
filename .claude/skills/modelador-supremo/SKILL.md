---
name: modelador-supremo
description: Use when the user wants to model a competitor's winning infoproduct and launch a superior offer end to end — "modelemos X", "modelador supremo", "creá la página de X", "lancemos X en <país>", "copiale el negocio a este competidor", or when they paste a competitor's landing/ad to build their own product from it. Covers competitor autopsy, core offer, brandbook, landing (Shopify or HTML), assets, checkout banner, welcome PDF and the first Meta Ads batch. First run does an onboarding (doctor + Shopify + image key + brand).
---

# Modelador Supremo

De la página de un competidor a un producto lanzado y vendiendo, en el país que elijas.

**Lo que este skill NO hace es clonar.** Modelar es tomar la demanda validada del competidor y
salir con **una oferta mejor que la suya**: mismo problema, mismo avatar, misma categoría, pero
mecanismo propio, big idea propia y un stack diseñado para ganarle exactamente donde él es
flojo. Si al terminar la oferta se parece al índice del competidor, el skill falló.

**Trabaja siempre desde la carpeta de esta skill** para los scripts (`~/.claude/skills/modelador-supremo`)
y escribe los archivos del producto en la **carpeta del producto** del usuario (ver §Carpetas).

---

## Primera vez: onboarding

Buscá `modelador-supremo.json` en la carpeta de trabajo del usuario, en sus padres (hasta 3
niveles) y en su carpeta personal (`~`). **Si no existe, hacé el onboarding** una sola vez y
guardalo en la carpeta de trabajo. Si existe, no vuelvas a preguntar nada de esto.

1. `node scripts/doctor.mjs --fix` — Node, Python (con `pymupdf` y `pillow`), Chrome, Shopify
   CLI, llave de imágenes, Codex. Ayudá a instalar lo que quede en rojo con el comando exacto
   del sistema del usuario (`doctor` lo imprime).
2. **Constructor de páginas:** ¿Shopify o otro? Si es Shopify, pedí el **dominio permanente**
   `xxxx.myshopify.com` (el vanity `mitienda.com` NO sirve: el CLI falla con «not authorized»;
   `scripts/shopify/dominio.py <vanity>` lo saca del HTML del storefront) y autenticá con
   `shopify store auth --store <dominio> --scopes read_themes,write_themes,read_files,write_files,read_products`.
   **Abre el navegador y espera**: lanzalo en segundo plano y sin timeout; el usuario autoriza.
   Después `python scripts/shopify/temas.py --tienda <dominio>` lista los temas: guardás el ID
   del publicado (`shopify_tema_publicado_id`, donde NUNCA se pushea), preguntás en qué carpeta
   bajar el tema (`shopify_tema_carpeta`, fuera del producto y del cerebro) y creás el tema
   borrador de trabajo (`metodo/landing-shopify.md` A.1-A.2) guardando `shopify_tema_borrador_id`.
   Si no es Shopify, guardá `constructor: "html"` y el nombre del constructor.
3. **Checkout:** ¿qué pasarela cobra? (Hotmart, impultienda, Stripe, otra). **Nunca el carrito
   de Shopify**: Shopify solo sirve la página, los precios van quemados en el HTML.
4. **Imágenes:** `APIMART_API_KEY` (https://apimart.ai → API Keys; gpt-image-2, ≈ USD 0,01
   por imagen). Va como variable de entorno o en `.env` (copiá `.env.example`). Si el usuario
   tiene Codex con suscripción, `doctor` lo detecta y las imágenes salen primero por ahí, gratis.
   Sin ninguna de las dos, la Fase 5 entrega los prompts para que las genere donde quiera.
   **Nunca uses una llave que no sea la del usuario.**
5. **Marca:** nombre de la marca, email de soporte e Instagram (van impresos en el PDF de
   bienvenida y en la landing).
6. **Meta Ads:** ¿tiene el conector de Meta Ads en Claude Code? (`ads_get_ad_accounts` responde).
   Si sí, guardá cuenta publicitaria, página de Facebook, cuenta de Instagram y píxel. Si no,
   la Fase 7 deja los creativos y copys listos para cargar a mano.
7. **Otras skills:** ¿tiene `anunciante-supremo` (produce los videos) y `admin-supremo` (monta
   y analiza campañas)? `doctor` las detecta en `~/.claude/skills/`.
8. **Cerebro:** ¿tiene un cerebro (carpeta con `CLAUDE.md` + `index.md` + `log.md` + `wiki/`)?
   Detectalo o preguntá dónde está; guardá `cerebro_ruta`. Detalle en `metodo/cerebro.md`.
9. Guardá todo en `modelador-supremo.json` (esquema en `plantillas/modelador-supremo.example.json`)
   y decile qué guardaste y que puede borrarlo para reconfigurar.

---

## Cómo está armado

Siete fases y **tres gates**. Un gate es un alto duro: se presenta, se espera el OK del usuario,
y recién entonces sigue. Sin los gates el skill degenera en un modelo inventando oferta y
estética en el mismo turno, sin nada contra qué contrastar.

```
FASE 0  Encuadre .................. el cerebro habla, después las 5 bloqueantes
FASE 1  Autopsia del competidor ... 🔒 GATE 1 — dónde le ganamos
FASE 2  La oferta superior ........ 🔒 GATE 2 — el core offer
FASE 3  Brandbook ................. 🔒 GATE 3 — el territorio visual
FASE 4  Landing ................... estructura calcada o uno de los 7 formatos
FASE 5  Assets y checkout
FASE 6  Bienvenida y Notas de Compra
FASE 7  Ads → LANZADO. El skill termina.
```

**Nada de HTML antes del Gate 3.** Ni una línea de CSS.

**Cada fase técnica lee su método en `metodo/`** antes de empezar. No se improvisa lo que ya
está escrito.

---

## FASE 0 — Encuadre

### 0.1. Primero el cerebro habla, después se pregunta

Si hay `cerebro_ruta`, antes de la primera pregunta leé y **reportá en tres líneas**:
- ¿el anunciante, la oferta o el nicho ya fueron descartados? (`cazas/descartados.md` si existe).
- ¿hay un producto del catálogo con este avatar? Su `avatar.md` y sus ángulos son insumo.
- ¿qué mercados ya ocupa un producto parecido? (`wiki/traducciones/`).

### 0.2. Las 5 bloqueantes

1. **¿Cuál es la oferta a modelar?** URL, capturas o texto pegado. Con URL: WebFetch. Si la
   página bloquea, pedí capturas — **no adivines la oferta**: toda la Fase 1 depende de leerla
   completa.
2. **¿Para qué país e idioma lanzamos?** Fija familia de mercado, ratio del stack, moneda,
   banda de ticket y segmentación de los ads.
3. **¿Checkout?** El de la config, o uno distinto para este producto. **Nunca el de Shopify.**
4. **¿Producto nuevo o variante de idioma de uno que ya existe?** Si es variante, no es
   trabajo para este skill: es un port de landing. Decilo y ofrecé el desvío.
5. **¿Experta/vocera?** Sí/No. Si sí: género, nombre local creíble, especialidad.

### 0.3. Lo que el país decide, sin volver a preguntarlo

Leé `metodo/precios-por-mercado.md`. Resumen:

| Familia | Ejemplos | Ratio stack | Descuento anunciado |
|---|---|---|---|
| Oeste | 🇵🇹 🇮🇹 🇫🇷 🇪🇸 🇭🇺(en €) | **2,8** | ~64 % |
| Centro | 🇨🇿 | **8,1** | ~88 % |
| Este | 🇷🇴 | **12,6** | ~92 % |

- La pregunta no es «¿cuál es el ratio del producto?» sino **«¿a qué familia se parece este destino?»**.
- **Banda sana de ticket: USD 13 – 22.** Lo que mata el ROAS es el ticket bajo, no el alto.
- Si la pasarela no soporta la moneda local, se elige un stack ya probado; no se convierte uno.

---

## FASE 1 — Autopsia del competidor 🔒 GATE 1

**Leé `metodo/autopsia-competidor.md` y seguilo.**

Se le puntúan al competidor los **8 ejes** de la ecuación de valor, se identifican sus **3 ejes
más flojos**, y esos tres se convierten en el pliego de condiciones de nuestra oferta. Sin
autopsia, la única referencia disponible para diseñar es el índice del competidor, y sale un clon.

**Sale:** la tabla de 8 ejes con puntaje y cita textual, el cuadrante de saturación, **el
pliego** (3 huecos, cada uno con la decisión que lo llena) y **la escalera del competidor leída
en su checkout** (order bumps con nombre, precio y promesa; §4 bis del método), que queda
guardada como fuente de los futuros bumps y upsells.

🔒 **El usuario mira la tabla y aprueba el pliego antes de que se escriba una palabra de oferta.**

---

## FASE 2 — La oferta superior 🔒 GATE 2

Sale `<Producto> CORE OFFER.txt`, **las 15 secciones y nada más** (molde en
`plantillas/core-offer.txt`).

**Antes de escribir: la voz del cliente.** Si el nicho × país no tiene un `voz-cliente.md`, juntá
20-40 **frases textuales de compradores** (reseñas, foros, comentarios de anuncios y de videos, en
el idioma del mercado), cada una con el link de donde salió, ordenadas por dolor, intento fallido,
deseo, fricción y desconfianza. Solo fuentes públicas; ninguna frase inventada ni «mejorada». Los
dolores del core offer se escriben con esas palabras, no con las del modelo. Si el usuario tiene
la skill `voz-cliente`, usala.

| Se conserva (es la demanda validada) | Se reemplaza (es donde ganamos) |
|---|---|
| El problema | La big idea |
| El avatar | El mecanismo único |
| La categoría de producto | El stack completo |
| El villano | El nombre |

Reglas ya decididas:
- **El stack se diseña contra el pliego de la Fase 1**, no contra el índice del competidor.
  Cada entregable y cada bono se justifican nombrando **qué eje flojo atacan**. Si un ítem no
  puede justificarse así, es relleno: sube el volumen (Eje 4) sin subir la probabilidad (Eje 2)
  y **baja** el valor percibido. Se saca.
- **Un bono = una objeción.** Dos bonos que matan la misma objeción se canibalizan.
- **Ratio del stack según la familia de mercado**, y la suma **exacta** al precio anclado. Sin
  números redondos falsos: un 11:1 no se cree.
- **La urgencia va sobre los bonos, no sobre el precio.** El producto sigue; lo que se pierde es
  el regalo.
- **El H1 promete dominio y mata una objeción en la misma línea.**
- **No prometer resultados** en nichos de salud. **No usar «real/reales»**: suena a generado.
- Colapsar el tiempo percibido: «en 30 segundos», «una noche, no un mes».

Reglas duras del archivo:
- **Solo las 15 secciones.** Nunca bloques de estado, advertencias, encuadres legales, tablas
  de «qué falta producir» ni marcas `[PROPUESTA]`/`[INFERIDO]`. Lo que haya que advertir va **en
  el chat**, nunca dentro del archivo.
- Los testimonios que aparezcan en la FAQ o en el stack son **modelos, no reales**, y eso se dice
  en el chat.

🔒 **El usuario aprueba el core offer antes de que se toque nada visual.**

---

## FASE 3 — Brandbook 🔒 GATE 3

**Leé `metodo/direccion-de-arte.md` y seguilo.**

> ⛔ **Si el competidor tiene un sistema visual propio, no se inventan territorios.** El territorio
> ES el del molde: su vistazo, sus tapas, sus bonos y —si vende por WhatsApp y no tiene landing—
> **su producto por dentro, bajado de sus anuncios de imagen y de sus videos**. El gate pasa a ser
> «este es su sistema y así lo calcamos», con las piezas del molde a la vista. Los 3 territorios
> de abajo quedan para productos sin molde visual (o con un molde tan flojo que no hay qué calcar).

1. **El brandbook se escribe ANTES que la landing.** Al revés hay que reconciliar la paleta
   contra imágenes ya generadas.
2. **Se derivan 3 territorios visuales candidatos de la big idea y del villano**, y el usuario
   elige uno. Un territorio no es una paleta: es un **concepto rector** que además declara **de
   qué se aparta**.
3. **Hay un antipatrón prohibido, con nombre y apellido.** Está en el método (§2 y §2 bis). Es
   el promedio del entrenamiento del modelo.
4. 🎨 **Los 3 territorios se MUESTRAN, no solo se describen.** Tres tarjetas lado a lado con los
   5 colores, una vista previa con el fondo real y un titular del producto en sus fuentes reales,
   y la recomendada marcada. Receta en `metodo/direccion-de-arte.md` §4.2. Elegir viendo la
   paleta y la tipografía es lo que hace la decisión rápida.

**Sale:** `<Producto> BRANDING.txt` con sus 7 secciones (molde en `plantillas/branding.txt`),
incluidos los **prompts base de generación de imágenes** (§6), que después se copian tal cual
para cada mockup y cada página del vistazo cambiando solo la descripción de la pieza.

🔒 **El usuario elige el territorio (y, si aplica, el formato de landing de la Fase 4). Recién
ahí empieza el HTML.**

---

## FASE 4 — Landing

⛔ **Si el competidor tiene landing, el copy CALCA su comunicación, sección por sección:** mismos
dolores, deseos, promesas y orden, con OTRAS palabras, y cada sección marcada en el borrador con
`[modela: …]`. Lo propio (mecanismo, stack, precio, garantía) sale del core offer. Una sección
que el molde no tiene se piensa dos veces antes de agregarla. Y la estética de la landing sale
del brandbook de la Fase 3, con tapas, mockups, bonos y banner en ese mismo sistema.

**El copy se escribe con `metodo/copy-de-landing.md`** — leelo ANTES de la primera línea y
pasá el checklist final de ese archivo antes de mostrar la página. Lo que más se erra en el
primer intento:
- **H1 = dream outcome + objeción muerta.** La big idea y el mecanismo NO van en la promesa: van
  en la sección del mecanismo.
- **Subtítulo** = promesa reforzada + cadena de «sin…» (la objeción de identidad primero).
- **CTAs** = «Sí, quiero + el deseo». Nunca el mecanismo, un número ni el nombre del producto.
- **Dolores** = «vos/tú + verbo de sufrimiento presente», cuerpo ≤ 3 líneas de escritorio.
- **El ahorro de la oferta va REMARCADO**: píldora con fondo de marca, moneda y % en negrita,
  con «hoy» adelante.
- La **sección firma** solo si el mecanismo ES la experiencia (app, calculadora); en productos
  simples (plantillas, PDFs) es el cuarto refuerzo del mecanismo y se saca.
- ⛔ **La entrega es «acceso inmediato», siempre** (al comprar recibe al instante el PDF de
  bienvenida de la Fase 6, con lo que trae y cuándo le llega cada pieza), aunque los entregables
  todavía no existan: en
  el hero, el sub-CTA, los chips de confianza, la FAQ de «¿cómo lo recibo?» y el CTA final, en
  el idioma de la página. **Nunca «envío por email en 24-48 h» en la landing**: el plazo vive solo
  adentro del PDF de bienvenida (Fase 6), que el comprador lee después de comprar.

**Método técnico: `metodo/landing-shopify.md`** (bloques Custom Liquid, CSS scopeado, el timer
con su clave por producto×idioma, subida de imágenes, ensamblado, preview y push a un **tema
borrador**). Si `constructor` no es Shopify, el mismo método tiene el **modo HTML**: se
entregan `landing/index.html` + `landing.css` + `img/` con instrucciones de pegado por sección.

### Qué estructura lleva la página

| El molde | Estructura |
|---|---|
| Competidor con buena página | Se calca la suya, sección por sección (arriba) |
| Competidor con página mala (plantilla vieja de plataforma de cursos) o **sin landing** (vende por WhatsApp / Messenger) | **Uno de los 7 formatos de `metodo/formatos-de-landing.md`**, con la comunicación del competidor volcada adentro: cambia el armado y la estética, no la promesa |
| Producto sin molde | El orden de catorce secciones (abajo) o uno de esos formatos |

Leé `metodo/formatos-de-landing.md` ANTES de elegir. Recomendá **un** formato en 2-3 líneas y
mostralo **junto al Gate 3** (no es un gate nuevo); si es el 3X1 o el 4X1 avisá ya en el Gate 2,
porque cambia el stack. El mismo archivo trae los criterios de mockups (§5), que valen para
cualquier estructura.

**La preview ya viene cargada** en `metodo/preview-formatos/` (no se genera de nuevo): al
recomendar el formato mostrale al usuario la captura larga del recomendado y la de la alternativa
(`largas/formato-N.jpg`, celular de 390 px con el nombre de cada bloque) y decile que puede abrir
`preview-formatos.html` en el navegador para recorrer los siete lado a lado, con «para qué
sirve», las imágenes que pide cada uno y los tipos de mockup. Para rehacerla o sumar un formato:
`_BRIEF.md` y `_capturas.py` de esa carpeta.

### El orden de catorce secciones

Orden validado:

> hero → dolores (4) → beneficios (6) → solución (+foto) → **cómo funciona en 3 pasos** →
> entregables → vistazo de producto → bonos → testimonios → oferta → reviews → garantía → FAQ →
> CTA final

- Los **beneficios van antes que la solución**: enganchan con los dolores que vienen arriba.
- La sección de **3 pasos** baja el tiempo y el esfuerzo percibidos justo antes de pedir el clic.
  El CTA va al final de esa sección, no antes.
- **Los CTA nombran el deseo en primera persona** — también los de compra: nunca el precio ni el
  nombre del producto en el botón. Los primeros van a un ancla interna (`#vg-oferta`); los de
  compra (oferta y CTA final), al checkout externo, con el marcador `[[URL_CHECKOUT]]` que
  `cablear.py --checkout` reemplaza.
- **Una** sección firma opcional, exclusiva de este producto, que nace del mecanismo único. Test:
  si se puede sacar sin que la página pierda, se saca.

### Ratios de imagen

**16:9** hero y mecanismo · **1:1** cada entregable y cada bono · **1:1** la experta ·
**4:5** las 10 del vistazo · **9:16** los 7 testimonios.

### Pulido final (opcional, si está la skill `impeccable`)

Con la landing armada, el copy y las imágenes cableadas y el preview andando, **antes del push**:
un `audit` y un `polish` de `impeccable` sobre el archivo de la sección, y `typeset` o `adapt`
solo si el audit lo pide. Decile siempre: *es un refinamiento; el sistema visual es el del
brandbook y no se toca; el copy no se toca; no se generan imágenes.* Prohibido acá todo lo que
rediseña o reescribe (`bolder`, `overdrive`, `delight`, `colorize`, `clarify`, `shape`, `craft`).
Si deja `.impeccable/`, `PRODUCT.md` o `DESIGN.md` en la carpeta del tema, borralos antes del
push. En la Fase 3 `impeccable` **no** se usa. Sin esa skill, este paso se salta.

---

## FASE 5 — Assets y checkout

**Leé `metodo/imagenes.md`.** Resumen:
- **Mockups** = fotos de objetos. **Vistazo** = screenshots planos. Dos recetas distintas, las
  dos salen del brandbook §6. Prompts en `_landing/prompts/<slot>.txt` + `_targets.json`,
  generación con `python scripts/imagenes/generar.py --targets ... --all`, y **siempre**
  `normalizar.py` antes de subir (aplana alfa y fija la medida exacta).
- **Testimonios**: capturas de WhatsApp compuestas en HTML con `plantillas/testimonios/render_chats.py`
  (tipografía exacta, gratis, sin errores de ortografía del generador; los de tipeo, si van, se
  ponen a propósito). Siete, cada una mata una objeción distinta.
- ⚖️ **Testimonios y urgencia: regla única** (manda sobre cualquier otro archivo del paquete).
  (1) Los chats se arman con mensajes **reales** de compradores o de prueba de lectura, con su
  permiso; si no hay ninguno todavía, el bloque queda comentado. Lo mismo vale para **reseñas,
  estrellas y puntaje** (`bloque-2.liquid` § 13). **El asistente no redacta chats ni reseñas sin un
  OK explícito de la persona, después de mostrarle esta advertencia.** Redactarlos uno mismo es decisión
  y responsabilidad de quien lanza: revisá las políticas de publicidad de Meta y la ley de defensa
  del consumidor del país. (2) Urgencia: o una **fecha de cierre real**, igual para todos, o el
  **contador de 15 minutos por sesión que vence los bonos, no el precio** (mecánica de
  `metodo/landing-shopify.md`); la misma advertencia vale para el contador. Sin urgencia, no hay
  contador.
- En un mercado nuevo las capturas del vistazo **no son páginas reales** (el PDF todavía no
  existe). La bajada de esa sección promete organización, no fotografía.
- 🎯 **EL BANNER DE CHECKOUT ES UN ENTREGABLE DE ESTA FASE, NO UN EXTRA.** 1738 × 905 px, con
  todo el texto dictado zona por zona (molde en `plantillas/prompts/banner_checkout.txt`; método
  completo en `metodo/banner-de-checkout.md`). Las referencias (foto de la experta, mockups) van con
  `--ref` de `generar.py`, que las manda por APIMART.
  **Proofread obligatorio**: es la pieza con más texto del set y donde el generador se equivoca.
  Estándar: (1) paleta, tipografía y tono de foto salen del **BRANDING del producto**; (2) si el
  producto tiene experta, aparece **con la misma cara** que en la landing (su foto va como
  referencia); (3) los entregables se ven como **objetos físicos con contenido visible**, nunca
  hojas en blanco ni tarjetas planas con ícono. Si ya existe un banner bueno de otro producto,
  pasalo como referencia visual de la maqueta.
  Va a `checkout/` en la carpeta del producto; **no** se sube a Shopify ni se cablea.
- Las imágenes generadas se **copian** de `_landing/img/` a las carpetas del producto
  (`Mockups/`, `Vistazo de producto/`, `Testimonios/`, `checkout/`). `_landing/` es la carpeta
  interna del pipeline, no el destino.

---

## FASE 6 — Bienvenida y Notas de Compra

**Leé `metodo/bienvenida.md`.** Es el PDF de 3 páginas que el checkout entrega desde la primera
venta: nombra los entregables y los bonos uno a uno, no los enlaza, y adentro lleva la caja que
promete los materiales **por email en un plazo máximo de 48 h**. Se construye desde
`plantillas/bienvenida/` (HTML + CSS + `esporta.py` con Chrome headless) con la identidad del
brandbook. **El molde está en español: se traduce entero al idioma del mercado**, junto con
`bienvenida.json`. El PDF terminado va a la **carpeta madre del producto**, no a `build/`.

> ⚠️ **No se prende ninguna campaña sin este PDF cargado en el checkout.** Es lo que hace que la
> primera venta no llegue a un comprador con las manos vacías.

> La landing **no se toca** por el plazo de entrega: sus promesas de acceso inmediato se quedan.
> La coherencia se cuida puertas adentro del PDF (un solo recordatorio de la espera, la caja).

---

## FASE 7 — Ads, y el skill termina

Los ángulos salen del pliego de la Fase 1: **el ángulo que mejor vende es el eje donde el
competidor es más flojo**, dicho como dolor del avatar. Los hooks se escriben con `metodo/hooks.md`.

⛔ **La tanda de testeo lleva entre 4 y 6 anuncios** (un conjunto por anuncio). Se cuenta antes de producir. Si la tanda
**modela los anuncios del competidor**, se eligen solo creativos con **7 días o más** corriendo
(menos que eso es un test, no un ganador), y si los videos que pasan ese piso no alcanzan se
completa con sus imágenes estáticas ganadoras.

1. **Guiones y copys** (siempre): 4-6 ángulos, cada uno con hook de texto + hook hablado +
   guion de 30-45 s + copy de Meta (texto primario, título, descripción). Van a
   `ADS/Grupo 1/ADn G1.txt` en la carpeta del producto (molde: `plantillas/ads/ADn-GN.txt`).
   `metodo/hooks.md` es la misma receta que usa `anunciante-supremo`: los campos `hook`,
   `narration`, `brollStart`, `hookStyle` son de sus briefs; sin esa skill, aplicá la fórmula y
   las reglas e ignorá los nombres de campo.
2. **Videos** (si tiene `anunciante-supremo`): invocala con los guiones (plantilla 1 B-roll +
   voz, o plantilla 2 UGC) y copiá los `.mp4` a `ADS/Grupo 1/`. Si no la tiene, decile que con
   esa skill los produce, y entregá los guiones.
3. **Campaña** (si tiene el conector de Meta Ads): montá la **ABO de testeo** con
   `metodo/campana-meta.md` — un conjunto por creativo, USD 7/día por defecto (5 mínimo), **con OK
   del total diario antes de crear**, broad, país por idioma,
   ubicaciones manuales sin WhatsApp ni Audience Network, objetivo Ventas/Compra, conjuntos y
   anuncios ACTIVOS, **campaña PAUSADA** (la prende el usuario). Si tiene `admin-supremo`,
   delegale el montaje y el análisis diario. Sin conector, dejá una tabla con creativo, copy,
   título y URL por anuncio para cargar a mano.

Con la landing viva, el checkout cobrando y los ads corriendo, **el producto está lanzado y en
validación.** Acá el skill deja de producir.

### El umbral, y a quién se le pasa la posta

**Leé `metodo/umbral-3-ventas.md`.** Al abrir un mercado el entregable es **landing + imágenes
+ banner de checkout + bienvenida + ads, y nada más**. Los entregables, los bonos, los bumps y
el documento maestro **se producen recién cuando hay 3 ventas** — dentro de las 48 h que promete
el PDF. Se registra como `⏸️ a las 3 ventas`, no como «faltan».

---

## Carpetas

```
<Carpeta de productos del usuario>/<PRODUCTO>/
├── <Producto> CORE OFFER.txt
├── <Producto> BRANDING.txt
├── <Producto> - Bienvenida y Notas de Compra.pdf     (esporta.py lo deja acá)
├── Bienvenida/build/          index.html · estilo.css · esporta.py · bienvenida.json
├── _landing/                  blocks/ · img/ · prompts/ · cdn_map.json · preview.html
├── Mockups/  Vistazo de producto/  Testimonios/  checkout/
└── ADS/Grupo 1/               ADn G1.txt (guion + copy) · ADn G1.mp4
```

En la primera corrida preguntá dónde quiere el usuario su carpeta de productos y guardala en
la config (`productos_ruta`).

---

## Cierre — registrar

- **Con cerebro** (`metodo/cerebro.md`): `wiki/productos/<slug>/` con frontmatter + `oferta.md`
  (con la tabla de la autopsia adentro: es lo que se relee cuando el mercado no compra),
  `avatar.md`, `anuncios.md`, `idiomas.md`; el nicho; los ángulos nuevos; `index.md`; y una
  línea en `log.md`: `## [AAAA-MM-DD] modelado | <Producto> <país> — lanzado`.
- **Sin cerebro:** `NOTAS.md` en la carpeta del producto (molde: `plantillas/NOTAS.md`) con la
  autopsia, el pliego, los ángulos usados y el estado (`⏸️ a las 3 ventas`).

---

## Reglas duras

- **Los tres gates no se saltan**, ni aunque la respuesta parezca obvia. Son el skill.
- **Todo lo que gasta pide confirmación** con el costo estimado (imágenes, videos, campaña).
- **Nunca pushear al tema publicado.** Siempre a un tema borrador (`--unpublished`) o con
  `--only` + `--nodelete` a un tema que el usuario indique; publica el usuario desde el admin.
- **Nunca copiar binarios al cerebro.** Solo rutas.
- **Nunca abrir un archivo del cerebro en modo escritura para reemplazarlo** (queda en 0 bytes
  si falla): escribir a temporal y renombrar, o usar la herramienta Write.
- **Ni una llave doble `{{` dentro de un bloque Custom Liquid**, ni comentada: Shopify lo parsea
  como Liquid antes que como HTML y el push muere.
- Si algo falla: primero `node scripts/doctor.mjs`, después la tabla de «Problemas frecuentes»
  de `INSTALACION.md`.

## Archivos

- `metodo/autopsia-competidor.md` — Fase 1, los 8 ejes y el pliego.
- `metodo/direccion-de-arte.md` — Fase 3, territorios y antipatrón.
- `metodo/copy-de-landing.md` — Fase 4, reglas de copy y checklist.
- `metodo/formatos-de-landing.md` — Fase 4, los 7 formatos de página bloque por bloque + mockups;
  `metodo/preview-formatos/` — una página demo y una captura larga por formato.
- `metodo/landing-shopify.md` — Fase 4, técnica (Shopify y modo HTML).
- `metodo/imagenes.md` — Fase 5, recetas, testimonios, banner.
- `metodo/bienvenida.md` — Fase 6, las 3 páginas y la caja de aviso.
- `metodo/hooks.md` · `metodo/campana-meta.md` — Fase 7.
- `metodo/precios-por-mercado.md` · `metodo/umbral-3-ventas.md` · `metodo/cerebro.md`.
- `plantillas/` — core offer, branding, landing, bienvenida, testimonios, prompts, config.
- `scripts/` — `doctor.mjs`, `shopify/`, `imagenes/`, `landing/`.
