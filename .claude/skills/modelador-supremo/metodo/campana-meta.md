# La primera campaña — ABO de testeo en Meta Ads

Lo mínimo para dejar el producto **en validación**: una campaña de testeo de creativos, montada
con el conector de Meta Ads, pausada, para que el usuario la revise y la prenda. Si el usuario
tiene `admin-supremo`, delegale el montaje y el análisis diario: este archivo es la versión
condensada de su método para que el modelador funcione solo.

**Antes de crear nada:** el PDF de bienvenida cargado en el checkout, la landing viva y verificada,
y el píxel disparando (o al menos existiendo) en la landing y el checkout.

## 1. La estructura: ABO, un conjunto por creativo

```
Campaña (sin presupuesto: eso la hace ABO)         PAUSADA
└── Conjunto AD1 G1   daily_budget 5-7 USD           ACTIVO
    └── Anuncio AD1 G1  (un creativo)                ACTIVO
└── Conjunto AD2 G1 …
```
4-6 conjuntos, uno por anuncio. **USD 7 por conjunto por defecto**, pero **antes de crear se
pide OK del total diario** (p. ej. 6 × USD 7 = USD 42/día); el usuario puede pedir 5. Si el presupuesto total no alcanza para USD 5 por conjunto,
se **achica la tanda**, nunca el presupuesto por conjunto.

## 2. Nombres (fijos)

- Campaña: `<PRODUCTO> <PAÍS> | G1 | ABO | DD-MM-AA` — la fecha es la del **arranque** (mañana).
  La abreviación del producto se fija la primera vez y no cambia (`GUIA`, `KIT`, `PLAN`).
- Conjunto y anuncio: `AD<n> G1` (el anuncio se llama **exactamente** igual que su conjunto).
- Creativo: `<PRODUCTO> AD<n> G1 Creative`. Archivos subidos: `<slug>-ad1-g1.png` (con prefijo de
  producto: varias campañas del mismo día en la misma cuenta chocan con nombres genéricos).

## 3. Parámetros de montaje

| Parámetro | Regla |
|---|---|
| **Objetivo / evento** | `OUTCOME_SALES` + `promoted_object: {pixel_id, custom_event_type: "PURCHASE"}`. Siempre. Si el píxel «no ve compras» es porque todavía no recibió el evento, no un motivo para optimizar a otro. |
| **Segmentación** | **Broad**: sin edad, sin género, sin intereses. `targeting_automation.advantage_audience: 0`. |
| **Países** | **Por idioma del producto.** Idioma de un solo país → ese país (italiano → IT, rumano → RO, checo → CZ). Idioma de varios → la región + `locales` del idioma (francés → Europa + francés; es el único caso con `locales`). Español e inglés → **preguntar siempre**. |
| **Ubicaciones** | **Manuales, sin WhatsApp y sin Audience Network** (spec en §4). Un conjunto creado sin ubicaciones explícitas sale en Advantage+ y mete WhatsApp sin avisar: es el default de la API. |
| **Atribución** | `[{CLICK_THROUGH: 7}, {VIEW_THROUGH: 1}]` |
| **Puja** | `optimization_goal: OFFSITE_CONVERSIONS` · `billing_event: IMPRESSIONS` · `bid_strategy: LOWEST_COST_WITHOUT_CAP` |
| **Hora de arranque** | `start_time` = mañana a las 00:00 o 02:00 **en la zona horaria de la cuenta** (ISO con offset). 02:00 si el mercado está adelantado respecto del usuario: al despertar ya hay gasto para frenar lo ineficiente. Si la sesión pasa la medianoche, decir explícitamente qué día se eligió. |
| **Creativos** | Video o imagen. La API **no sube desde el disco**: hace falta una URL pública directa (Shopify Files sirve; Drive no) o un `video_id` de la biblioteca de la cuenta. Los videos exigen miniatura (`image_url`); cualquiera sirve. Meta se cuelga con mp4 de frame rate variable: `ffprobe` lo diagnostica. |
| **Copys** | Texto primario + título + descripción por anuncio, escritos desde el guion. CTA siempre `LEARN_MORE`. Sin encuadre educativo al pie: Meta aprueba igual. |
| **URL de destino** | La landing. Si el usuario usa un tracker externo (Utmify u otro), su cadena de parámetros va en `url_tags` del creativo inline. |
| **Mejoras automáticas** | `degrees_of_freedom_spec` como string JSON con todas las features en `OPT_OUT`. El checkbox «anuncios multianunciante» no existe en la API: lo destilda el usuario a mano. |
| **Activación** | Conjuntos y anuncios `ACTIVE`; **la campaña `PAUSED`**. La prende el usuario. |

## 4. Specs que se pasan tal cual

**`targeting` de cada conjunto** (ejemplo Italia):
```json
{
  "geo_locations": {"countries": ["IT"], "location_types": ["home", "recent"]},
  "locales": [],
  "targeting_automation": {"advantage_audience": 0},
  "publisher_platforms": ["facebook", "instagram", "messenger", "threads"],
  "facebook_positions": ["feed", "instream_video", "story", "search", "facebook_reels",
                         "facebook_reels_overlay", "profile_feed", "notification"],
  "instagram_positions": ["stream", "story", "reels", "explore_home", "profile_feed", "ig_search"],
  "messenger_positions": ["story"],
  "threads_positions": ["threads_stream"],
  "device_platforms": ["mobile", "desktop"]
}
```
`location_types` explícito: sin él Meta guarda un tipo dado de baja y el conjunto no se puede
duplicar en Ads Manager. Meta agrega `frequently_in` por su cuenta: cosmético, se tolera.

**Creativo inline** (`ads_create_ad`), imagen:
```json
{"name": "<PROD> AD1 G1 Creative",
 "url_tags": "<cadena del tracker, si usa>",
 "object_story_spec": {"page_id": "<page>", "instagram_user_id": "<ig>",
   "link_data": {"link": "<landing>", "picture": "<URL pública de la imagen>",
     "message": "<texto primario>", "name": "<título>", "description": "<descripción>",
     "call_to_action": {"type": "LEARN_MORE"}}},
 "degrees_of_freedom_spec": "{\"creative_features_spec\":{\"image_touchups\":{\"enroll_status\":\"OPT_OUT\"},\"text_optimizations\":{\"enroll_status\":\"OPT_OUT\"},\"enhance_cta\":{\"enroll_status\":\"OPT_OUT\"},\"add_text_overlay\":{\"enroll_status\":\"OPT_OUT\"},\"image_animation\":{\"enroll_status\":\"OPT_OUT\"},\"text_generation\":{\"enroll_status\":\"OPT_OUT\"},\"video_auto_crop\":{\"enroll_status\":\"OPT_OUT\"},\"media_type_automation\":{\"enroll_status\":\"OPT_OUT\"},\"site_extensions\":{\"enroll_status\":\"OPT_OUT\"},\"description_automation\":{\"enroll_status\":\"OPT_OUT\"}}}"}
```
Video: igual con `video_data` (`video_id`, `image_url`, `message`, `title`, `call_to_action:
{type: LEARN_MORE, value: {link}}`) en vez de `link_data`.

- ⛔ **La imagen va como `picture` DENTRO de `link_data`.** En el top-level Meta la ignora en
  silencio y scrapea el `og:image` de la landing, que en una tienda compartida puede ser la foto
  de OTRO producto. Síntoma: varios creativos con el mismo `image_hash`. Una campaña arrancó así y
  gastó antes de que alguien lo viera en Ads Manager.
- **Sin `instagram_user_id` el anuncio no se entrega en Instagram.**
- Los creativos son inmutables: si algo salió mal, creativo nuevo + anuncio nuevo.

## 5. El orden exacto

1. `ads_get_ad_accounts` → la cuenta de la config. `ads_get_datasets` → verificar que el píxel
   existe (y si dispara `Purchase`).
2. Subir los creativos: imágenes a Shopify Files (`scripts/shopify/subir_imagenes.py`) y
   **mirarlas** bajadas (el MD5 no sirve: Shopify recomprime); videos con
   `ads_creative_upload_media` (o `ads_create_upload_url` + `ads_finalize_upload` si son pesados;
   los nombres pueden cambiar: mirá las tools que expone tu conector) o, si está deshabilitado en la cuenta, el usuario los sube a la
   biblioteca desde Ads Manager y se usa su `video_id`.
3. **OK del total diario** (N conjuntos × USD por conjunto) de la persona. Sin OK, no se crea nada.
   Después, `ads_create_campaign` (`objective: OUTCOME_SALES`, `buying_type: AUCTION`, `status: PAUSED`,
   `special_ad_categories: []`).
4. `ads_create_ad_set` × N con el `targeting` completo desde el primer intento.
5. `ads_create_ad` × N con el creativo inline.
6. **Verificar, y esto no se negocia:** `ads_get_ad_preview` de **CADA** anuncio, mirado a ojo
   (el create nunca falla por imagen equivocada: crea el anuncio mal en silencio) · releer cada
   conjunto: `targeting` seteado (los campos **sin** prefijo `effective_`; si solo hay
   `effective_*`, quedó en automático → `ads_update_entity` con el targeting completo, el update
   reemplaza, no mergea) · `daily_budget`, `start_time`, `promoted_object`, `attribution_spec`.
7. Entregar el link de Ads Manager (`ads_manager_url` viene en la respuesta) con la lista de lo
   creado y la frase: **«todo activo salvo la campaña: la prendés vos después de revisar»**.

## 6. Pozos de ejecución

- Un `INTERNAL` al **activar** es transitorio: reintentar hasta 3. En un **create**, el objeto ya
  existe: no reintentar a ciegas (duplica).
- Un `DISAPPROVED` recién creado suele ser transitorio: revierte a `PENDING_REVIEW` solo.
- El conector **no borra** anuncios (`DELETED` se fuerza a `PAUSED`): un anuncio malo se pausa y
  se renombra `… MALO — borrar`; la eliminación la hace el usuario en Ads Manager.
- Cambiar el presupuesto de una campaña activa la pausa (quirk de la API).
- Un conjunto = un creativo: si murió el conjunto, murió el creativo.

## 7. Después del lanzamiento (posta a `admin-supremo` o al usuario)

Se lee desde los USD 2-3 gastados por conjunto, todos los días a la mañana. Ganador = ROAS ≥ 2
dos días seguidos; se apaga lo que gastó el 50 % del precio del producto sin una venta. El
ganador nunca salta del testeo al escalado duro: pasa por pre-escala. Ese método entero vive en
`admin-supremo`; si el usuario no la tiene, decírselo.

## 8. Registro

En `anuncios.md` del cerebro (o `NOTAS.md`): tabla del Grupo 1 con conjunto, creativo, ángulo (y
el eje del pliego), copy, título, y los IDs de campaña / conjuntos / anuncios. Y la línea del log:
`## [AAAA-MM-DD] campaña | <PRODUCTO PAÍS G1> — montada (N conjuntos, USD X/día)`.
