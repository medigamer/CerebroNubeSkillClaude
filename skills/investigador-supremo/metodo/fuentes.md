# Cómo se vuelca cada fuente (y en qué archivo queda)

Fuentes: Meta · impultienda · Hotmart · IsMyCheckout · CSV.

Todo va a la carpeta de la corrida `<corrida>` = `<corridas_dir>/<YYYY-MM-DD>/`. **Los volcados los hacen subagentes**
(`Agent`, `subagent_type: "volcador"`; si ese agente no existe en la máquina, `general-purpose` con modelo barato) que escriben archivos y devuelven **solo** una línea por
archivo (nombre, cantidad de entidades, error si hubo). La sesión nunca recibe un JSON de Meta ni de una tienda en el chat.

```
<corrida>/
├── meta/raw/<account_id>/campaign_<ventana>.json · adset_<ventana>.json · adset_daily.json · ad_<ventana>.json · *_p2.json
├── meta/<account_id>.json            ← lo arma meta_armar.py
├── ventas/impultienda/<store_id>/anuncio_8d.json · campana_hoy.json · campana_ayer.json · campana_anteayer.json · anuncio_30d.json · conjunto_hoy.json …
├── ventas/hotmart/ventas.json        ← lo escribe hotmart_sck.mjs
├── ventas/imc/<slug>/orders.json
├── ventas/csv/*.csv
├── ventas/normalizado.json           ← lo escribe ventas.py
├── cruce.json · propuesta.json       ← los escribe cruce.py
```

Fechas: `HOY` = día de negocio (huso `utc_offset`); `8d` = de `HOY−7` a `HOY`; `30d` = de `HOY−29` a `HOY`.

## Meta (conector MCP de Meta Ads) — un subagente por 2-4 cuentas

Brief para el subagente (copiar, completando `<…>`; una cuenta por bloque; carpeta destino absoluta):

> Volcá con `ads_get_ad_entities` la cuenta `<account_id>` (`<nombre>`, moneda `<moneda>`) a la carpeta
> `<corrida>/meta/raw/<account_id>/`. Generá un `client_conversation_id` de 20 caracteres al principio y reusalo; pasá
> `client_model` con tu identificador; `include_additional_context: false`; `limit: 500`. **Antes de pasar campos,
> verificalos con `ads_get_field_context`** si alguno falla.
> Llamadas (un archivo por llamada, nombre exacto):
> 1. `campaign_<ventana>.json` para ventana en `today, yesterday, last_3d, last_7d, maximum` — `level: campaign`,
>    `date_preset: <ventana>`, sin filtro de estado (los apagados se filtran después), `fields`: `id, name, effective_status,
>    status, created_time, start_time, daily_budget, bid_strategy, amount_spent, impressions, clicks, cpm, ctr, cpc,
>    landing_page_view, omni_initiated_checkout, offsite_conversion_fb_pixel_purchase,
>    offsite_conversion_fb_pixel_purchase_values, purchase_roas`.
> 2. `adset_<ventana>.json` (las mismas 5 ventanas) — `level: adset`, mismos campos más `campaign_id, campaign_name`.
> 3. `adset_daily.json` — `level: adset`, `date_preset: last_7d`, `time_increment: "1"`, `fields`: `id, name, campaign_id,
>    amount_spent, offsite_conversion_fb_pixel_purchase, offsite_conversion_fb_pixel_purchase_values, omni_initiated_checkout,
>    landing_page_view`.
> 4. Si en `campaign_maximum` hay campañas cuyo nombre contiene `<madre_patron>` (p. ej. «CBO MADRE»): `ad_<ventana>.json`
>    (5 ventanas) — `level: ad`, `filtering: [{"field": "campaign_id", "operator": "IN", "value": [<ids de esas campañas>]}]`
>    (**`campaign_id`, no `campaign.id`**), `fields`: `id, name, adset_id, campaign_id, campaign_name, effective_status,
>    amount_spent, impressions, clicks, cpm, ctr, cpc, landing_page_view, omni_initiated_checkout,
>    offsite_conversion_fb_pixel_purchase, offsite_conversion_fb_pixel_purchase_values`.
> Guardado: si el resultado llega inline, escribí el texto del resultado tal cual (JSON entero) con Write. Si llega como
> «Error: result … saved to <ruta>.txt», **copiá ese archivo** con un comando de shell a la ruta destino (no lo retipees).
> Si la respuesta trae `pagination.next_cursor`, repetí la llamada con `cursor` y guardá como `<mismo nombre>_p2.json`,
> `_p3.json`… Ignorá `next_actions`. No analices nada: tu salida es una línea por archivo (`archivo · n entidades` o el error).

Después: `python -X utf8 <skill>/scripts/meta_armar.py --dir <corrida> --config investigador-supremo.json`. Imprime una
línea por cuenta con campañas, conjuntos, madres y errores (ventanas faltantes, paginación pendiente).

Pozos conocidos: el filtro `effective_status IN [ACTIVE]` a veces devuelve PAUSED igual (por eso no se filtra);
`last_7d` excluye hoy; montos vienen como `"$3,38 USD"` y porcentajes como `"2,63%"` (lo normaliza `lib_norm.num`);
cuentas con `is_queryable: false` se saltean y se declaran.

## impultienda (conector MCP `impultienda_*`) — un subagente por 15-20 tiendas

1. `impultienda_listar_tiendas` → guardar como `<corrida>/ventas/impultienda/tiendas.json` (la lista de ids). Si
   `fuentes.impultienda.tiendas` es una lista, solo esas.
2. Por tienda (`store_id`), con `impultienda_campanas_utm` y `limit: 100`, un archivo por llamada en
   `<corrida>/ventas/impultienda/<store_id>/`:
   - `anuncio_8d.json` — `nivel: anuncio`, `desde: <HOY−7>`, `hasta: <HOY>`.
   - `campana_hoy.json` — `nivel: campana`, `periodo: hoy` · `campana_ayer.json` — `periodo: ayer` ·
     `campana_anteayer.json` — `nivel: campana`, `desde = hasta = <HOY−2>`.
   - Solo en las tiendas de productos con CBO madre: `anuncio_30d.json` — `nivel: anuncio`, `periodo: ultimos_30_dias`.
   - **Segunda pasada** (cuando `propuesta.json → segunda_pasada` lo pide): `conjunto_hoy.json`, `conjunto_ayer.json`,
     `conjunto_anteayer.json` — `nivel: conjunto` con los mismos períodos.
   Guardar el `structuredContent` (o el JSON entero del resultado) tal cual. Si `filas_omitidas > 0`, anotarlo en la línea de salida.
3. Los UTM esperados: `utm_campaign` = «NOMBRE <campaign_id>», `utm_medium` = «NOMBRE <adset_id>», `anuncio`/`utm_content` =
   «NOMBRE <ad_id>» (el id es el último número largo). Sin ids en los UTM, las ventas solo se pueden acreditar por tienda
   (`fuentes.tiendas_campana`).

## Hotmart (API) — un comando, sin subagente

```bash
node --env-file=<ruta al .env> <skill>/scripts/hotmart_sck.mjs --dir <corrida> --dias 31
```
Necesita `HOTMART_CLIENT_ID`, `HOTMART_CLIENT_SECRET`, `HOTMART_BASIC` en ese `.env` (nunca se copian ni se imprimen).
Escribe `ventas/hotmart/ventas.json` con cada venta (APPROVED/COMPLETE), su `sck` y el neto (productor + coproductor).
Formato del `sck` esperado: `FB` + sep + `<campaña>|<campaign_id>` + sep + `<conjunto>|<adset_id>` + sep + `<anuncio>|<ad_id>`
(sep = `fuentes.hotmart.sck_separador`, default `hQwK21wXxR`; el nombre se corta en el **último** `|`). `neto` en la config:
`productor+coproductor` (default) · `productor` · `bruto`.

## IsMyCheckout (conector MCP `imc_*`) — un subagente

`imc_list_tiendas` → por tienda `imc_orders` (`store: <slug>`) → `<corrida>/ventas/imc/<slug>/orders.json` tal cual.
`ventas.py` toma las órdenes `pagado`, el día por `created_at` y los ids de `utm_campaign` / `utm_medium` / `utm_content`;
sin ids, la venta va por tienda (`fuentes.tiendas_campana: {"<slug>": "<campaign_id | fragmento del nombre>"}`).

## CSV (cualquier otra pasarela: Shopify, Stripe, Kiwify, PayPal…)

`<corrida>/ventas/csv/<lo que sea>.csv` con encabezados `dia` (YYYY-MM-DD), `campaign_id`, `adset_id`, `ad_id` (los que
haya), `ingreso` (en USD, neto si se puede) y opcional `tienda`. Una fila por venta. Sirve también para pegar a mano un
export del panel de la pasarela.

## Formato común (`ventas/normalizado.json`, lo escribe `ventas.py`)

```json
{"hoy": "2026-11-01", "fuentes": ["impultienda (4 tiendas)", "hotmart (120 ventas …)"], "notas": ["…"],
 "filas": [{"fuente": "impultienda", "nivel": "conjunto", "periodo": "8d", "id": "1202…", "nombre": "AD1 G1", "tienda": "…", "ventas": 3, "ingreso": 66.27}]}
```
`nivel` ∈ campana · conjunto · anuncio · tienda · producto; `periodo` ∈ 8d · hoy · ayer · anteayer · 30d. Si se agrega
una pasarela nueva, se escribe un adaptador en `ventas.py` que produzca estas filas y nada más cambia.
