# Kit: atribución de ventas por anuncio, sin Utmify

> **Qué es.** Un sistema para saber **qué anuncio de Meta produjo cada venta** leyendo la venta en tu pasarela de cobro (Hotmart, Impultienda o IsMyCheckout) y cruzándola con el gasto de Meta. Reemplaza a Utmify y al píxel como fuente de ROAS por anuncio: la venta real la tiene la pasarela, no Meta.
> **Para quién.** Para alguien que ya vende infoproductos con Meta Ads y trabaja con Claude Code conectado al conector de Meta Ads y al MCP de su pasarela.
> **Cómo se usa.** Pegá este archivo entero en Claude Code, en la carpeta de tu cerebro. Claude lee todo, te hace 3 preguntas (Fase 0) y recorre **solo** las ramas que aplican a lo que usás. Lo que no usás se ignora.
> Origen: FLUNA, 04-11-2026. Medido en la cuenta de origen: 92 % de las ventas de Hotmart quedan atribuidas a un anuncio; Utmify veía 1 de cada 3.

---

## 0. Reglas para Claude (leer antes de hacer nada)

1. **Solo lo que aplica.** La Fase 0 define las ramas. No instales piezas de una pasarela que la persona no usa.
2. **Utmify no se propone, no se instala, no se conecta.** Este kit lo reemplaza. Si la persona lo tiene, puede darlo de baja al terminar la Fase 5.
3. **Nunca imprimir ni copiar credenciales** (client secret de Hotmart, tokens de MCP). Van en un `.env`, se leen con `node --env-file`.
4. **Nada que ya vende se toca sin verificar antes y después.** El bloque de la landing (Paso 2) se instala sobre un tema duplicado o se verifica con las 3 pruebas del Paso 2.4 antes de dar por hecho.
5. **El gate del final tiene que poder fallar.** Terminar el kit = una venta real (o un clic real) aparece atribuida al anuncio correcto en la pasarela. Si no se puede verificar, se dice «sin verificar», no «listo».
6. **La cadena de parámetros se decide por el checkout al que apunta ESE anuncio**, no por la persona. Alguien que cobra por Hotmart y por Impultienda usa la cadena de Hotmart en los anuncios que mandan a Hotmart y la de Impultienda en los que mandan a Impultienda (las dos comparten los `utm_*`, Paso 1).
7. **Registrar en el cerebro de la persona** (Fase 6): qué pasarela usa qué fuente, la cadena exacta de parámetros, dónde viven el script y el `.env`, y la regla «el ROAS por anuncio sale de la pasarela, nunca del píxel».
8. Scripts largos se escriben en archivos (herramienta Write, UTF-8), nunca por heredoc de bash. Todo lo del kit vive en una carpeta `atribucion/` dentro del cerebro de la persona (`.env`, script, salidas JSON); el `.env` va al `.gitignore` si el cerebro es un repo.

---

## Fase 0 — Mapa de la persona (3 preguntas, después verificar)

Preguntar, en un solo mensaje:

1. **¿Por dónde cobrás?** Hotmart · Impultienda · IsMyCheckout (puede ser más de una, por producto o por mercado).
2. **¿Dónde viven tus landings?** Shopify · Impultienda (tienda clásica con landing) · el anuncio va **directo al checkout**, sin landing.
3. **¿Cómo creás los anuncios?** Por API con Claude (conector de Meta) · a mano en el Administrador de anuncios · las dos.

Verificar sin preguntar (una llamada cada una; si falla, parar y decirlo):

| Qué | Cómo |
|---|---|
| Conector de Meta Ads | `ads_get_ad_accounts` responde con las cuentas |
| MCP de Impultienda (si cobra por ahí) | `impultienda_listar_tiendas` responde |
| MCP de IsMyCheckout (si cobra por ahí) | `imc_list_tiendas` responde |
| Hotmart (si cobra por ahí) | `node -v` ≥ **20.6** (el script usa `--env-file`). Las credenciales se crean en el Paso 3.1 |

**Tabla de rutas.** Marcar las que aplican y ejecutar solo esas:

| Pasarela | Paso 1 (parámetros del anuncio) | Paso 2 (landing) | Paso 3 (leer ventas) |
|---|---|---|---|
| Hotmart | 1.2 cadena base + `sck` | Shopify → 2.2 bloque · directo al checkout → 2.1 (nada) | 3.1 script `hotmart-ventas-por-anuncio.mjs` |
| Impultienda | 1.1 cadena base (plantilla oficial) | Impultienda → 2.1 (nada) · Shopify → 2.2 bloque | 3.2 `impultienda_campanas_utm` |
| IsMyCheckout | 1.1 cadena base (plantilla oficial) | Shopify → 2.2 bloque · directo → 2.1 (nada) | 3.3 `imc_ventas_por_anuncio` (3.3.1 resuelto 04-11) |

El Paso 4 (cruce con gasto de Meta) y la Fase 5 (verificación) son para todos.

---

## Cómo funciona (para entender qué se está instalando)

```
Anuncio de Meta ──url_tags──▶ Landing ──reenvía los parámetros──▶ Checkout ──guarda el origen──▶ Venta
                                                                                                  │
      Gasto por anuncio (conector de Meta)  ◀────── se cruzan por anuncio ────────────────────────┘
                                                      = ROAS por anuncio, con ventas reales
```

- **Meta rellena** `{{campaign.name}}`, `{{adset.name}}`, `{{ad.name}}`, `{{ad.id}}`, etc. en cada clic real sobre el anuncio publicado, si los pusiste en «Parámetros de URL» del anuncio. En la **vista previa** y en un link copiado a mano **no** se rellenan: llegan como `{{campaign.name}}` literal.
- **La landing no hereda nada por sí sola.** El botón de compra es un link fijo; si hay una página propia entre el anuncio y el checkout, los parámetros mueren ahí salvo que un script los copie al botón (Paso 2).
- **Cada pasarela guarda el origen con su nombre.** Hotmart guarda **solo** el parámetro `sck` (lo devuelve como `purchase.tracking.source_sck` en su API; los `utm_*` no llegan a la API). Impultienda e IsMyCheckout guardan los `utm_*` y los muestran por campaña / conjunto / anuncio.
- **El píxel de Meta subestima** (en Hotmart ve 1 de cada 3 o 4 compras por el consentimiento de cookies; en Impultienda hay campañas con 0 por píxel y decenas en la tienda). Por eso ninguna decisión de apagar o escalar se toma con el píxel: se toma con la pasarela.

---

## Paso 1 — Parámetros de URL del anuncio

Se ponen a nivel **anuncio**, en «Seguimiento → Parámetros de URL» (`url_tags` en la API). El link del anuncio (landing o checkout) va aparte, sin parámetros.

### 1.1 Cadena base (Impultienda e IsMyCheckout, tal cual)

```
utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}
```

Es la plantilla oficial de las dos plataformas: Impultienda la muestra en **Estadísticas → Campañas UTM** (recuadro «Pegá esto en Meta», botón «Copiar»); IsMyCheckout la devuelve `imc_preparar_campana(store, destino)` junto con el link final, el píxel y el evento. **No se recorta ni se inventa otra.** `utm_id` (el id del anuncio) es lo que cruza gasto con ventas en el tablero de Meta de cada plataforma; sin él caen a cruzar por nombre y, si hay nombres repetidos, esas ventas van a «sin atribuir». Las dos agrupan `conjunto = utm_term`, `anuncio = utm_content`.

### 1.2 Hotmart: cadena base + `sck`

```
utm_source=facebook&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&utm_id={{ad.id}}&sck=FBhQwK21wXxR{{campaign.name}}|{{campaign.id}}hQwK21wXxR{{adset.name}}|{{adset.id}}hQwK21wXxR{{ad.name}}|{{ad.id}}hQwK21wXxR{{placement}}
```

- `hQwK21wXxR` es el **separador**. Se puede dejar ese o elegir otro de 10 letras y números que nunca aparezca en los nombres de campaña. **Una vez elegido no se cambia**: el script del Paso 3.1 lo recibe con `--sep` (o `SCK_SEPARADOR` en el `.env`).
- El id de cada nivel va **después del último `|`** de su tramo. Los nombres pueden tener `|` adentro: el parser corta en el último.
- `sck` es el único parámetro que Hotmart guarda. Va **directo en la cadena**, así sirve igual con landing en el medio (el bloque del Paso 2.2 lo reenvía como está) o con el anuncio directo al checkout.
- Los `utm_*` de la cadena **no sirven para atribuir en Hotmart** (no llegan a su API): están para que la landing aplique la regla de último clic y para que la misma persona use una sola familia de parámetros en todas sus pasarelas.
- **Si ya tenés anuncios con la cadena de Utmify** (la que lleva `xcod=FB…` en vez de `sck=`): los que pasan por una landing con el bloque del Paso 2.2 siguen funcionando (el bloque copia `xcod` → `sck`); los que van directo al checkout no atribuyen hasta que se les ponga `sck`. El parser del Paso 3.1 entiende las dos formas.

### 1.3 Cómo se mete la cadena en el anuncio

| Cómo crea los anuncios | Qué hacer |
|---|---|
| **Por API con Claude** | `ads_create_ad` con el creativo **inline**: `{"object_story_spec": {...}, "url_tags": "<cadena>"}` (o `object_story_id` + `url_tags` para una publicación existente). `ads_create_creative` **no expone** `url_tags`, y `ads_get_creatives` **no lo devuelve**: no se puede leer por API, se confirma en Ads Manager → Anuncio → Seguimiento. Después de verificarlo en los primeros anuncios no hace falta mirarlo cada vez: entra bien de forma consistente. |
| **A mano en Ads Manager** | Anuncio → Seguimiento → «Parámetros de URL» → pegar la cadena. **Con «publicación existente» el campo no es editable**: hay que crear el anuncio nuevo desde el creativo, o por API con `object_story_id` + `url_tags`. |

Ventas anteriores a poner la cadena nunca van a quedar atribuidas: no se reasignan.

---

## Paso 2 — La landing reenvía los parámetros al checkout

### 2.1 Cuando no hay nada que hacer

- **Landing en Impultienda** (tienda clásica): la landing y el checkout pasan tal cual las UTM que trajo la visita. Nada que instalar.
- **El anuncio va directo al checkout** (Hotmart, Impultienda o IsMyCheckout): los parámetros llegan solos.

### 2.2 Landing en Shopify: el bloque de `theme.liquid`

Va en `layout/theme.liquid`, **justo antes de `</body>`**. Es el archivo que envuelve todas las páginas de la tienda: una landing nueva lo hereda sola; **una tienda nueva arranca sin nada** y hay que copiarlo.

Qué hace: lee los parámetros de la URL por la que entró la visita, los guarda en `sessionStorage` (y en `localStorage` por 7 días para el que vuelve otro día), y se los pega a todos los links hacia los dominios de checkout de `DOMINIOS`, al cargar la página y otra vez en el momento del clic. Regla de **último clic**: si llega un anuncio distinto al guardado, descarta la sesión anterior entera (sin esto la venta se le acredita a la campaña anterior: un dato falso, peor que no tener dato). Si no hay anuncio, los links de **Hotmart** salen con `sck=sinad_<dominio del referrer>` o `sinad_directo`, para que ninguna venta de Hotmart llegue sin `sck`; los otros checkouts quedan intactos.

**Configurar antes de pegar:** la lista `DOMINIOS`. Dejar solo los dominios de los checkouts que la persona usa (Hotmart: `pay.hotmart.com` y `go.hotmart.com`); agregar el dominio propio si el checkout lo tiene (por ejemplo `pago.tumarca.com`). Un sufijo con punto adelante (`.impultienda.ar`) cubre todos los subdominios.

```liquid
{%- comment -%}
  Reenvía los parámetros de tracking (utm_*, sck, xcod, fbclid, …) de la URL a los links del checkout.
  Sin esto la atribución muere en la landing. Regla de último clic incluida.
{%- endcomment -%}
<script>
(function () {
  // === CONFIGURAR: dominios de TU checkout (hostname exacto o sufijo con punto adelante) ===
  var DOMINIOS = ['pay.hotmart.com', 'go.hotmart.com', '.impultienda.ar', '.ismycheckout.com'];
  // Si tu checkout usa dominio propio (ej. pago.tumarca.com), agregalo a la lista. Sacá los que no usás.
  var CLAVES = /^(utm_|xcod$|sck$|src$|fbclid$|gclid$|ttclid$)/;
  var SELECTOR = DOMINIOS.map(function (d) { return 'a[href*="' + d + '"]'; }).join(', ');
  function esCheckout(h) {
    for (var i = 0; i < DOMINIOS.length; i++) {
      var d = DOMINIOS[i];
      if (d.charAt(0) === '.' ? (h === d.slice(1) || h.slice(-d.length) === d) : h === d) return true;
    }
    return false;
  }
  function esHotmart(h) { return /(^|\.)hotmart\.com$/.test(h); }
  try {
    var url = {};
    new URLSearchParams(location.search).forEach(function (v, k) { if (CLAVES.test(k)) url[k] = v; });
    function leer(st) { try { return JSON.parse(st.getItem('attr_track') || '{}') || {}; } catch (e) { return {}; } }
    var guardados = {};
    try { guardados = leer(sessionStorage); } catch (e) {}
    // El que vuelve otro día (pestaña nueva) recupera su anuncio de localStorage, hasta 7 días.
    if (!Object.keys(guardados).length) {
      try { var previo = leer(localStorage); if (previo._t && Date.now() - previo._t < 7 * 864e5) guardados = previo; } catch (e) {}
    }
    delete guardados._t;
    // Regla de último clic: si llega un anuncio distinto, se descarta la sesión anterior entera.
    var marcaNueva = url.sck || url.xcod || url.utm_id || url.utm_content;
    var marcaVieja = guardados.sck || guardados.xcod || guardados.utm_id || guardados.utm_content;
    if (marcaNueva && marcaNueva !== marcaVieja) guardados = {};
    Object.keys(url).forEach(function (k) { guardados[k] = url[k]; });
    // Hotmart guarda `sck`, no `xcod`: si la cadena trae xcod (formato Utmify) y no sck, se copia.
    if (url.xcod && !url.sck) guardados.sck = url.xcod;
    else if (!guardados.sck && guardados.xcod) guardados.sck = guardados.xcod;
    try { sessionStorage.setItem('attr_track', JSON.stringify(guardados)); } catch (e) {}
    if (Object.keys(guardados).length) {
      try { var copia = {}; Object.keys(guardados).forEach(function (k) { copia[k] = guardados[k]; }); copia._t = Date.now(); localStorage.setItem('attr_track', JSON.stringify(copia)); } catch (e) {}
    }
    // Sin anuncio, el sck igual dice de dónde llegó (solo para links de Hotmart): sinad_<referrer> o sinad_directo.
    var sinad = null;
    if (!guardados.sck) {
      var ref = '';
      try { ref = new URL(document.referrer).hostname; } catch (e) {}
      sinad = 'sinad_' + (ref || 'directo').replace(/[^a-z0-9.-]/gi, '').slice(0, 40);
    }
    function arreglar(a) {
      try {
        var u = new URL(a.href);
        if (!esCheckout(u.hostname)) return;
        Object.keys(guardados).forEach(function (k) { if (!u.searchParams.has(k)) u.searchParams.set(k, guardados[k]); });
        if (sinad && esHotmart(u.hostname) && !u.searchParams.has('sck')) u.searchParams.set('sck', sinad);
        a.href = u.toString();
      } catch (e) {}
    }
    function todos() { document.querySelectorAll(SELECTOR).forEach(arreglar); }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', todos); else todos();
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest && e.target.closest(SELECTOR);
      if (a) arreglar(a);
    }, true);
  } catch (e) {}
})();
</script>
```

### 2.3 Instalación

**Desde el admin de Shopify (sin CLI):** Tienda online → Temas → ⋯ → **Duplicar** (respaldo) → en el tema publicado ⋯ → Editar código → `layout/theme.liquid` → Ctrl+F `</body>` → pegar el bloque antes de esa línea → Guardar.

**Por CLI (`shopify theme`):** bajar el `theme.liquid` vivo (`shopify theme pull --only layout/theme.liquid`), diffear contra el local antes de pisar, agregar el bloque, `shopify theme push --only layout/theme.liquid --allow-live`, volver a bajar y confirmar. El CLI corre solo desde una carpeta que sea un tema (con `layout/`, `sections/`, `templates/`, `config/`).

El bloque va **una sola vez** por tema. Si el tema ya tiene otro script que toque los links del checkout, mirarlo antes: dos scripts escribiendo el mismo parámetro se pisan.

### 2.4 Verificación (las 3 pruebas, en orden)

| # | Prueba | Tiene que pasar |
|---|---|---|
| 1 | Abrir la landing con `?utm_source=TEST&utm_id=111&sck=TEST111&fbclid=F1`; clic derecho en el botón de compra → «Copiar dirección del enlace» | El link al checkout trae `utm_source=TEST`, `utm_id=111`, `fbclid=F1` y `sck=TEST111` |
| 2 | En **la misma pestaña**, volver a abrir con `?utm_id=222&sck=OTRO222` y copiar de nuevo | Trae `222` / `OTRO222` y **ni rastro** de `TEST` |
| 3 | Entrar con parámetros, navegar a otra página de la tienda, volver al producto sin parámetros | Los parámetros siguen en el botón |

En consola del navegador: `document.querySelector('a[href*="hotmart.com"]').href` (o el dominio del checkout que corresponda). Si falla la 1, el bloque no está antes de `</body>` del tema **publicado** o el dominio del checkout no está en `DOMINIOS`. Navegadores muy viejos (sin `URL` ni `closest`) no ejecutan el bloque y esa venta llega «sin sck»: es parte del residuo normal, no se persigue si la cobertura ya es ≥ 85 %.

---

## Paso 3 — Leer las ventas por anuncio en la pasarela

### 3.1 Hotmart: el script `hotmart-ventas-por-anuncio.mjs`

**Credenciales (una sola vez).** En Hotmart: **Herramientas → Credenciales Hotmart API** (sección Developers) → crear credencial → copiar `client_id`, `client_secret` y `basic`. Van en `atribucion/.env` (nunca en el chat, nunca en una página del cerebro):

```
HOTMART_CLIENT_ID=...
HOTMART_CLIENT_SECRET=...
HOTMART_BASIC="Basic ..."
SCK_SEPARADOR=hQwK21wXxR
```

`HOTMART_BASIC` lleva el prefijo `Basic ` incluido, entre comillas por el espacio. Node ≥ 20.6, sin dependencias.

**Primera corrida (prueba de credenciales):**

```bash
cd atribucion && node --env-file=.env hotmart-ventas-por-anuncio.mjs --dias 1
```

Si responde `hotmart /security/oauth/token falló 401`: `client_id`/`client_secret` mal copiados o `HOTMART_BASIC` sin el prefijo `Basic `. Si falla `/payments/api/v1/sales/history` con 403, la credencial no tiene permiso de ventas: rehacerla en Hotmart.

**Uso normal:**

```bash
node --env-file=.env hotmart-ventas-por-anuncio.mjs --dias 7 --nivel anuncio --offset -3
```

- `--nivel anuncio | conjunto | campana | todos` · `--dias 7` · `--offset` = huso del negocio en horas respecto de UTC (Argentina `-3`; default: el de la máquina) · `--producto <product_id>` filtra un producto · `--json salida.json` escribe el detalle para cruzarlo con Meta (Paso 4).
- Imprime la cobertura (ventas con anuncio en el `sck` / total) y la tabla por nivel: ventas, **neto total (productor + coproductor)**, neto del productor, días con venta, id de Meta y nombre. La moneda es la que Hotmart usa para liquidar las comisiones de esa cuenta y se imprime en el encabezado. Para el ROAS real usar el neto total: con un coproductor al 50 % el neto del productor es la mitad.
- Solo cuenta ventas `APPROVED` y `COMPLETE` (la API sin filtro de estado devuelve solo esas). Reembolsos no entran.
- Lo que no es anuncio queda contado aparte: **sin `sck`** (llegó pelado), **`sinad_*`** (orgánico o directo, lo pone el bloque de la landing), **macro sin expandir** (`{{campaign.name}}` literal: clic desde la vista previa o un link copiado a mano, no es un error de configuración), **marketplace de Hotmart** (`HOTMART_SITE`, `HOTMART_PRODUCT_PAGE`).
- Si la cobertura baja de **85 %**, el script avisa: revisar los `url_tags` de los anuncios y el reenvío de la landing. Un `sinad_l.facebook.com` o `sinad_l.instagram.com` casi siempre es un anuncio con los parámetros rotos.

Guardarlo como `atribucion/hotmart-ventas-por-anuncio.mjs`:

```js
// hotmart-ventas-por-anuncio.mjs — ventas de Hotmart de los últimos N días, atribuidas a
// campaña / conjunto / anuncio de Meta por el `sck` que viajó desde el anuncio.
//
// Uso (desde la carpeta donde está el .env con HOTMART_CLIENT_ID, HOTMART_CLIENT_SECRET, HOTMART_BASIC):
//   node --env-file=.env hotmart-ventas-por-anuncio.mjs [--dias 7] [--nivel anuncio|conjunto|campana|todos]
//        [--sep hQwK21wXxR] [--offset -3] [--json salida.json] [--producto <product_id>]
//
// --sep     separador del sck (el mismo que pusiste en los url_tags del anuncio). También SCK_SEPARADOR en el .env.
// --offset  huso del negocio en horas respecto de UTC (ej. -3 Argentina). Default: el de la máquina.
// --json    además de la tabla, escribe un JSON con el detalle por anuncio para cruzarlo con el gasto de Meta.
//
// Solo lectura. No imprime ni escribe credenciales. Node >= 20.6 (por --env-file; fetch nativo).

const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith('--')) { args[a.slice(2)] = process.argv[i + 1] && !process.argv[i + 1].startsWith('--') ? process.argv[++i] : true; }
}
for (const k of ['HOTMART_CLIENT_ID', 'HOTMART_CLIENT_SECRET', 'HOTMART_BASIC']) {
  if (!process.env[k]) { console.error(`falta ${k} en el .env`); process.exit(2); }
}
if (!/^Basic /.test(process.env.HOTMART_BASIC)) { console.error('HOTMART_BASIC tiene que empezar con "Basic " (ponelo entre comillas en el .env)'); process.exit(2); }
const DIAS = Number(args.dias || 7);
const NIVEL = String(args.nivel || 'anuncio');
if (!['anuncio', 'conjunto', 'campana', 'todos'].includes(NIVEL)) { console.error('--nivel tiene que ser anuncio | conjunto | campana | todos'); process.exit(2); }
if (args.json === true) { console.error('--json necesita una ruta de archivo'); process.exit(2); }
const SEP = String(args.sep || process.env.SCK_SEPARADOR || 'hQwK21wXxR');
const OFFSET_H = args.offset !== undefined ? Number(args.offset) : -new Date().getTimezoneOffset() / 60;
const PRODUCTO = args.producto ? String(args.producto) : null;

const AUTH_URL = 'https://api-sec-vlc.hotmart.com/security/oauth/token';
const HISTORY_URL = 'https://developers.hotmart.com/payments/api/v1/sales/history';
const COMMISSIONS_URL = 'https://developers.hotmart.com/payments/api/v1/sales/commissions';
const ID_META_RE = /^\d{10,}$/;

async function fetchJson(url, opt) {
  let r = await fetch(url, opt);
  if (r.status === 429 || r.status >= 500) { await new Promise(res => setTimeout(res, 2000)); r = await fetch(url, opt); }
  if (!r.ok) throw new Error(`hotmart ${new URL(url).pathname} falló ${r.status}`); // sin query string: ahí viajan credenciales
  return r.json();
}
async function pedirToken() {
  const body = new URLSearchParams({ grant_type: 'client_credentials', client_id: process.env.HOTMART_CLIENT_ID, client_secret: process.env.HOTMART_CLIENT_SECRET });
  const j = await fetchJson(AUTH_URL, { method: 'POST', headers: { Authorization: process.env.HOTMART_BASIC, 'Content-Type': 'application/x-www-form-urlencoded' }, body: body.toString() });
  return j.access_token;
}
async function paginar(base, token, params) {
  const items = []; let page; let n = 0;
  for (;;) {
    const u = new URL(base);
    for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
    if (page) u.searchParams.set('page_token', page);
    const j = await fetchJson(u, { headers: { Authorization: `Bearer ${token}` } });
    items.push(...(j.items ?? [])); n++;
    const nx = j.page_info?.next_page_token;
    if (!nx || nx === page || n > 200) break;
    page = nx;
  }
  return items;
}

// --- sck ---------------------------------------------------------------------------------
// Forma normal:  FB<SEP><campaña>|<id><SEP><conjunto>|<id><SEP><anuncio>|<id><SEP><placement>
// Forma vieja:   utm_campaign=<campaña>|<id>&utm_medium=<conjunto>|<id>&utm_content=<anuncio>|<id>
// Los nombres pueden tener `|` adentro: el id es lo que sigue al ÚLTIMO `|` de cada tramo.
function tramo(s) {
  if (typeof s !== 'string') return null;
  const i = s.lastIndexOf('|');
  if (i < 0) return null;
  const id = s.slice(i + 1).trim();
  return ID_META_RE.test(id) ? { id, nombre: s.slice(0, i).trim() } : null;
}
export function parsearSck(sck) {
  if (!sck || typeof sck !== 'string') return null;
  if (sck.includes('{{')) return null; // macro sin expandir ({{campaign.name}}): clic desde la vista previa o un link copiado a mano
  sck = sck.replace(/%7C/gi, '|');   // a veces el `|` llega URL-encoded
  let campana = null, conjunto = null, anuncio = null;
  if (sck.includes(SEP)) {
    const t = sck.split(SEP); // t[0] = 'FB', t[1] campaña, t[2] conjunto, t[3] anuncio, t[4] placement
    campana = tramo(t[1]); conjunto = tramo(t[2]); anuncio = tramo(t[3]);
  } else if (sck.includes('utm_')) {
    const p = new URLSearchParams(sck.startsWith('?') ? sck.slice(1) : sck);
    campana = tramo(p.get('utm_campaign')); conjunto = tramo(p.get('utm_medium') || p.get('utm_term')); anuncio = tramo(p.get('utm_content'));
  }
  if (!campana && !conjunto && !anuncio) return null;
  return { campana, conjunto, anuncio };
}

// --- ventana: desde la medianoche (huso del negocio) de hace DIAS-1 días hasta ahora ---------
const end = Date.now();
const diaInicio = new Date(end - (DIAS - 1) * 86400000 + OFFSET_H * 3600000).toISOString().slice(0, 10);
const start = Date.parse(diaInicio + 'T00:00:00.000Z') - OFFSET_H * 3600000;
const fechaLocal = ms => new Date(ms + OFFSET_H * 3600000).toISOString().slice(0, 10);

const token = await pedirToken();
// history sin filtro de status devuelve solo APPROVED + COMPLETE (los reembolsos se piden aparte con transaction_status).
const [hist, coms] = await Promise.all([
  paginar(HISTORY_URL, token, { start_date: start, end_date: end, max_results: 500 }),
  paginar(COMMISSIONS_URL, token, { start_date: start, end_date: end, max_results: 500 }),
]);
const neto = new Map();
let MONEDA = null; // moneda en que Hotmart liquida las comisiones de esta cuenta (USD, BRL, EUR, …)
for (const c of coms) {
  let p = 0, cp = 0;
  for (const x of c.commissions || []) {
    if (x.source === 'PRODUCER') p += Number(x.commission?.value || 0);
    if (x.source === 'COPRODUCER') cp += Number(x.commission?.value || 0);
    if (!MONEDA && x.commission?.currency_code) MONEDA = x.commission.currency_code;
  }
  neto.set(c.transaction, { productor: p, coproductor: cp });
}
MONEDA = MONEDA || '?';

const ventas = hist
  .filter(it => !PRODUCTO || String(it.product.id) === PRODUCTO)
  .map(it => {
    const n = neto.get(it.purchase.transaction);
    return {
      tx: it.purchase.transaction, product_id: String(it.product.id), producto: it.product.name,
      fecha: fechaLocal(it.purchase.approved_date || it.purchase.order_date), status: it.purchase.status,
      sck: it.purchase?.tracking?.source_sck || '',
      neto_total: n ? n.productor + n.coproductor : null, neto_productor: n ? n.productor : null,
    };
  });

// --- agregación ---------------------------------------------------------------------------
const stats = { ventas: ventas.length, conAnuncio: 0, sinSck: 0, sinad: 0, macroSinExpandir: 0, hotmartPropio: 0, otroSck: 0, sinNeto: 0 };
const porNivel = { campana: new Map(), conjunto: new Map(), anuncio: new Map() };
const detalle = [];
for (const v of ventas) {
  const ids = parsearSck(v.sck);
  if (!ids) {
    if (!v.sck) stats.sinSck++;
    else if (v.sck.startsWith('sinad_')) stats.sinad++;
    else if (v.sck.includes('{{')) stats.macroSinExpandir++;
    else if (v.sck.startsWith('HOTMART_')) stats.hotmartPropio++; // HOTMART_SITE / HOTMART_PRODUCT_PAGE: vino del marketplace de Hotmart
    else stats.otroSck++;
    detalle.push({ ...v, campana: null, conjunto: null, anuncio: null });
    continue;
  }
  stats.conAnuncio++;
  if (v.neto_total === null) stats.sinNeto++;
  detalle.push({ ...v, campana: ids.campana?.id ?? null, conjunto: ids.conjunto?.id ?? null, anuncio: ids.anuncio?.id ?? null });
  for (const nivel of ['campana', 'conjunto', 'anuncio']) {
    const t = ids[nivel]; if (!t) continue;
    const e = porNivel[nivel].get(t.id) ?? { id: t.id, nombre: t.nombre, ventas: 0, neto_total: 0, neto_productor: 0, dias: new Set() };
    e.ventas++;
    e.neto_total += v.neto_total ?? 0; e.neto_productor += v.neto_productor ?? 0; e.dias.add(v.fecha);
    porNivel[nivel].set(t.id, e);
  }
}

const r2 = x => Math.round(x * 100) / 100;
function tabla(nivel) {
  const filas = [...porNivel[nivel].values()].sort((a, b) => b.ventas - a.ventas || b.neto_total - a.neto_total);
  console.log(`\n== ${nivel} (${filas.length}) — ventas · neto ${MONEDA} total (productor+coproductor) · neto productor · días con venta · id · nombre`);
  for (const f of filas) {
    console.log(`${String(f.ventas).padStart(4)} ${r2(f.neto_total).toFixed(2).padStart(10)} ${r2(f.neto_productor).toFixed(2).padStart(10)} ${String(f.dias.size).padStart(3)}  ${f.id}  ${f.nombre}`);
  }
}
console.log(`Hotmart ${fechaLocal(start)} → ${fechaLocal(end)} (huso UTC${OFFSET_H >= 0 ? '+' : ''}${OFFSET_H}) · separador «${SEP}» · neto en ${MONEDA}${PRODUCTO ? ` · producto ${PRODUCTO}` : ''}`);
const pct = stats.ventas ? ((stats.conAnuncio / stats.ventas) * 100).toFixed(1) : 'n/d';
console.log(`ventas APPROVED/COMPLETE: ${stats.ventas} · con anuncio en el sck: ${stats.conAnuncio} (${pct} %) · sin sck: ${stats.sinSck} · sinad_* (orgánico/directo): ${stats.sinad} · macro sin expandir {{…}}: ${stats.macroSinExpandir} · marketplace de Hotmart: ${stats.hotmartPropio} · otro sck: ${stats.otroSck} · con anuncio pero sin neto: ${stats.sinNeto}`);
if (stats.ventas && stats.conAnuncio / stats.ventas < 0.85) console.log('⚠️ cobertura < 85 %: revisar url_tags de los anuncios y el reenvío de parámetros de la landing (paso 2 del kit).');
for (const nivel of NIVEL === 'todos' ? ['campana', 'conjunto', 'anuncio'] : [NIVEL]) tabla(nivel);

if (args.json) {
  const { writeFileSync, renameSync } = await import('node:fs');
  const salida = {
    desde: fechaLocal(start), hasta: fechaLocal(end), dias: DIAS, separador: SEP, moneda: MONEDA, stats,
    anuncios: [...porNivel.anuncio.values()].map(e => ({ ...e, dias: [...e.dias], neto_total: r2(e.neto_total), neto_productor: r2(e.neto_productor) })),
    conjuntos: [...porNivel.conjunto.values()].map(e => ({ ...e, dias: [...e.dias], neto_total: r2(e.neto_total), neto_productor: r2(e.neto_productor) })),
    campanas: [...porNivel.campana.values()].map(e => ({ ...e, dias: [...e.dias], neto_total: r2(e.neto_total), neto_productor: r2(e.neto_productor) })),
    ventas: detalle,
  };
  writeFileSync(args.json + '.tmp', JSON.stringify(salida, null, 1));
  renameSync(args.json + '.tmp', args.json);
  console.log(`\nJSON → ${args.json}`);
}
```

**Pozo conocido (opcional de implementar):** una venta `APPROVED` que llega sin `sck` a veces es una referencia de pago (boleto, Multibanco) vencida y vuelta a emitir; la transacción `EXPIRED` o `CANCELLED` anterior del mismo comprador y producto sí tenía el `sck`. Para recuperarlas, pedir `sales/history` con `transaction_status=EXPIRED` y `CANCELLED` y heredar el `sck` por `buyer.email` + `product.id`.

### 3.2 Impultienda: `impultienda_campanas_utm`

```
impultienda_campanas_utm(store_id, nivel: 'anuncio', periodo: 'ultimos_7_dias')   # o desde/hasta YYYY-MM-DD
```

- Una llamada por tienda. Devuelve `utm.filas` (ventas aprobadas, ingresos en la moneda de la tienda; `conjunto` = utm_term y `anuncio` = utm_content, **por nombre**) y `sin_utm` (lo que llegó sin campaña). Un upsell post-compra suma ingresos pero no ventas. `sesiones` y `conversion_pct` solo vienen a nivel `campana`.
- Los días son **días de calendario del huso de la tienda**, no UTC.
- Si la cuenta tiene **UTMIFLOW** (plan Max) con la cuenta publicitaria conectada, el bloque `meta_ads` ya trae gasto, ROAS, CPA y ganancia por anuncio (cruzados por `utm_id`): el Paso 4 viene resuelto. Si no, el gasto se saca del conector de Meta (Paso 4).
- Nombres repetidos de conjuntos o anuncios mandan esas ventas a `sin_atribuir`: la salida es `utm_id` en la plantilla (1.1) o renombrar en Meta.
- Caso medido que justifica todo esto: una campaña con **0 ventas por píxel y 13 ventas en la tienda** (ROAS real 2,27). Nunca apagar algo de Impultienda por el píxel.

### 3.3 IsMyCheckout: `imc_ventas_por_anuncio`

```
imc_ventas_por_anuncio(store, nivel: 'anuncio', d: 7)     # r = 'hoy' | 'ayer' | '3d' o desde/hasta
```

Devuelve por anuncio (`utm_content`, por nombre): visitas, pagos iniciados (`checkouts`), ventas, ingresos y, con Meta conectado en IMC, gasto y ROAS. `imc_veredicto_campanas` aplica reglas encima. La columna `checkouts` ve más que el «pago iniciado» de Meta (caso: 0 en Meta, 4 checkouts en IMC) y sirve como señal de intención.

#### 3.3.1 ✅ Pozo RESUELTO por IsMyCheckout el 04-11-2026 (era: la orden pagada perdía el UTM en 2 de cada 3 ventas)

**Estado actual:** IMC setea la cookie `imc_utm` en el `GET` del checkout y `/whop-campos/datos` completa el UTM vacío. Verificado el 06-11: 7 de 8 ventas core con `utm_content` desde el 04-11 (100 % después del deploy), incluidas ventas **sin bump**. Desde el 04-11, `imc_ventas_por_anuncio` sirve para apagar y escalar. Ventas anteriores al 04-11 no se recuperan. Lo que sigue queda como historia (y como método si el pozo reaparece en otra plataforma).

Medido en 5 tiendas, 7 días: 29 ventas pagadas, solo 10 con UTM, aunque `checkouts` por anuncio sí estaba poblado. Causa (verificada en el navegador): el checkout de IMC crea la orden provisoria con `POST /whop-campos` al cargar la página, **antes** del beacon `POST /a`, que es el único que manda los `utm_*` y setea la cookie `imc_utm`. La orden solo queda atribuida si `/whop-campos` vuelve a correr con la cookie puesta (bump marcado, «Atrás», revisita). No es un problema de la landing ni de Meta: **el arreglo es del dueño de IsMyCheckout**.

Lo que se hacía mientras no estaba arreglado (solo para ventas anteriores al 04-11):
- `imc_ventas_por_anuncio` **subestima ×3**: no sirve para apagar ni escalar. El total de la tienda sale de `imc_orders` / `imc_hoy`; la venta se ubica por conjunto con el píxel y la hora.
- Pedirle el arreglo al dueño de IMC (chat «Dueño» del panel) con este texto:

> Hola, encontramos por qué 2 de cada 3 ventas nos llegan sin UTM aunque el checkout sí los registra en `checkouts`. En la página del checkout el script de Whop llama a `POST /whop-campos` al cargar (crea la orden provisoria, sin campos utm) y recién después corre el beacon `POST /a`, que es el único que manda los `utm_*` y setea la cookie `imc_utm`. La orden nace antes de que exista la cookie, y `/whop-campos/datos` no la actualiza. Solo queda con UTM si `/whop-campos` vuelve a correr (bump marcado, «Atrás», revisita). ¿Pueden setear `imc_utm` en el GET del checkout cuando la URL trae utm, o mandar los utm en el FormData de `/whop-campos`, y completar el UTM vacío en `/whop-campos/datos`? Gracias.

- **Cómo saber si ya lo arreglaron:** abrir `https://<tienda>.ismycheckout.com/checkout/<producto>?utm_source=FB&utm_content=DIAG_AD&utm_id=1` en una pestaña sin cookies y mirar en la pestaña Red que `/whop-campos` salga con la cookie `imc_utm` o con `utm_*` en el cuerpo. A las 48 h, comparar en `imc_orders` cuántas órdenes `pagado` tienen `utm_content` vacío: la cobertura tiene que pasar a ≥ 90 %.

---

## Paso 4 — Cruzar con el gasto de Meta = ROAS por anuncio

Si la pasarela ya cruza con Meta (UTMIFLOW en Impultienda; Meta conectado en IsMyCheckout), este paso viene hecho: usar su ROAS. Si no:

1. **Gasto por anuncio** con el conector de Meta: `ads_get_ad_entities` a nivel anuncio (`level: "ad"`), con el campo de gasto y los ids (`id`, `name`, `campaign_id`, `adset_id`), en la **misma ventana de días** que la pasarela (`time_range` con `since`/`until`). Antes de la primera llamada confirmar los nombres exactos de los campos con `ads_get_field_context`. Si hay más de una cuenta publicitaria, una llamada por cuenta.
2. **Unir con la pasarela:**
   - **Hotmart → por id.** El `sck` trae `campaign.id`, `adset.id` y `ad.id` (tabla del script o `anuncios[].id` del JSON). Cruzar por `ad.id`.
   - **Impultienda e IsMyCheckout → por nombres.** Sus filas vienen por `utm_campaign` / `utm_term` / `utm_content` (nombres). Cruzar por la terna **campaña · conjunto · anuncio**, que es única dentro de una campaña; nunca por el nombre del anuncio solo (el mismo «AD2 G1» vive en varias campañas).
3. **ROAS por anuncio = ingresos de la pasarela / gasto.** Para Hotmart usar el **neto total** (productor + coproductor) si el objetivo es el ROAS del negocio, o el neto del productor si se mira solo la caja propia; dejar escrito cuál se usa. Para Impultienda e IMC, los ingresos vienen en la moneda de la tienda: convertir a la del gasto antes de dividir.
4. **Husos horarios:** Meta corta el día en el huso de la cuenta publicitaria; Impultienda e IMC en el de la tienda; el script de Hotmart en `--offset`. Para que cierre, usar ventanas de ≥ 7 días y, al comparar un día puntual, marcarlo «aproximado».
5. **Salida:** tabla `anuncio · campaña · gasto · ventas · ingresos · ROAS · días con venta`, más una línea con las ventas **sin anuncio** (no se reparten: se informan).

Sumar por conjunto o campaña es sumar las filas; no volver a leer la pasarela por nivel.

---

## Fase 5 — Verificación de punta a punta (el gate que puede fallar)

Primero, en Ads Manager → Anuncio → Seguimiento → «Parámetros de URL», confirmar que la cadena está pegada en un anuncio de cada pasarela. La **vista previa** de Meta no rellena las macros (llega `{{campaign.name}}` literal), así que para ver ids numéricos hace falta un **clic real** sobre el anuncio publicado (desde el feed, en el teléfono propio) o esperar la primera venta.

| Pasarela | Prueba | Pasa si |
|---|---|---|
| Hotmart con landing | Pruebas 1-3 del Paso 2.4 en la landing real | `sck` llega al botón; después de la primera venta real, el script 3.1 la muestra bajo su anuncio con ids numéricos |
| Hotmart directo | Clic real sobre el anuncio publicado y copiar la URL final del checkout | Trae `sck=FB<SEP>…` con ids numéricos (no `{{…}}`) |
| Impultienda | Clic real y a las 24-48 h `impultienda_campanas_utm` | Sin venta: la sesión aparece a nivel `campana` en la fila de la campaña (`sesiones`), no en `sin_utm`. Con venta: la fila del anuncio a nivel `anuncio` |
| IsMyCheckout | `imc_ventas_por_anuncio` muestra `checkouts` por anuncio y, con ventas, la fila del anuncio | En `imc_orders`, órdenes `pagado` con `utm_content` vacío ≤ 10 % (desde el 04-11) |

Resultado esperado a 7 días: **≥ 85-90 % de las ventas con anuncio identificado**. Menos que eso = diagnóstico, no ROAS: anuncios sin `url_tags` (los más viejos), landing sin el bloque o con el dominio del checkout fuera de `DOMINIOS`, `sinad_l.facebook.com` (parámetros rotos en un anuncio).

---

## Fase 6 — Registrar en el cerebro de la persona

Dejar escrito (en `CLAUDE.md` o en una memoria, con fecha):

- **Fuente de ventas por anuncio según pasarela:** Hotmart → `sck` de la API (`atribucion/hotmart-ventas-por-anuncio.mjs`, ruta del `.env`, separador usado, `--offset`) · Impultienda → `impultienda_campanas_utm` · IsMyCheckout → `imc_ventas_por_anuncio` (pozo 3.3.1 resuelto por IMC el 04-11-2026).
- **La cadena exacta de `url_tags`** por pasarela y la regla: va en **todos** los anuncios, siempre, tal cual; se elige por el checkout al que apunta el anuncio.
- **Regla fija:** apagar o escalar se decide con la pasarela × gasto de Meta. El píxel es respaldo.
- Qué tiendas o temas tienen el bloque de reenvío (Paso 2) y que una tienda nueva arranca sin él.
- Fecha y cobertura medida en la Fase 5, para comparar la próxima vez.

---

## Anexo — Pozos que ya le pasaron a alguien

| Pozo | Qué se ve | Qué hacer |
|---|---|---|
| Regla de último clic ausente | La venta se acredita a la campaña anterior; los `utm_*` dicen otra cosa | El bloque del Paso 2.2 ya la trae; no simplificarlo |
| Cadena con `xcod` y sin `sck` (herencia de Utmify) | Hotmart recibe la venta sin origen aunque la URL tenía todo | `sck` directo en la cadena (1.2); el bloque copia `xcod` → `sck` por compatibilidad |
| Botón con `go.hotmart.com` (hotlink) en vez de `pay.hotmart.com` | El bloque no le pega nada | Los dos dominios van en `DOMINIOS` |
| Nombres con `\|` | Campañas con 0 ventas en el ranking aunque vendieron | El id es lo que sigue al **último** `\|`; el script ya lo hace |
| `%7C` en vez de `\|` | Un `sck` que no parsea | El script lo decodifica |
| `{{campaign.name}}` literal | Visitas o ventas con la plantilla sin reemplazar | Clics desde la vista previa o un link copiado a mano; no es un error de configuración |
| Coproducción al 50 % | El neto del productor es la mitad; el ROAS parece la mitad | Usar neto total (productor + coproductor) para el ROAS real |
| Píxel como fuente | Campañas que venden aparecen con 0 | Pasarela siempre; píxel solo respaldo |
| Nombres de anuncio repetidos | Impultienda manda las ventas a `sin_atribuir`; en Meta el mismo nombre vive en varias campañas | `utm_id` en la plantilla; cruzar por terna campaña · conjunto · anuncio |
| Tienda Shopify nueva | Ventas sin origen de golpe | El bloque es por tema: copiarlo a cada tienda nueva |
| Navegadores viejos | Un residuo de ventas «sin sck» que no baja | Normal; no perseguirlo con cobertura ≥ 85 % |
| IsMyCheckout | Órdenes sin UTM | Antes del 04-11: pozo 3.3.1 (resuelto). Después: anuncio sin `utm_content` o link sin UTM; reportar a IMC el id de orden si fue venta Whop sin bump |
