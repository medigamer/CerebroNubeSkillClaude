# Las estructuras — el pipeline de campañas y los parámetros de montaje

Qué campaña se monta en cada momento de la vida de un creativo, y con qué configuración. Es la
metodología de Franco (Ancla y Luz) en versión portable.

## El mapa

| Etapa | Cuándo | Estructura | Presupuesto | Pasa a la siguiente con |
|---|---|---|---|---|
| **1. Testeo** | producto nuevo o tanda nueva de creativos | **ABO de testeo**: 4-6 conjuntos (hasta 7), **1 anuncio por conjunto** | **$5/día mínimo** por conjunto · **$7 recomendado** | **ROAS ≥ 2 dos días seguidos** → ganador |
| 1b. Testeo de variaciones | hooks o formato de un anuncio que ya ganó | **CBO de testeo**: misma estructura, presupuesto en la campaña; desde 3 anuncios | **$20/día mínimo** en la campaña ($30 habitual) | idem |
| **2. Pre-escala** | el anuncio es ganador | **CBO Pocket** (3-5 conjuntos, 1-5 ganadores por conjunto, con post ID) **o ABO Pocket** (30 conjuntos × $1,29) | Pocket **$30/día mínimo** · ABO Pocket 30 × $1,29 | **ROAS > 1,8 durante 1-2 días** → aguanta escala dura |
| **3. Escalado duro** | pasó la pre-escala | **Cost Cap** (escalera $3-$14) · **ABO Cost Cap** (escalera $3-$10, $10/conjunto) · o Pocket agresiva: CBO a **$50/día** · ABO Pocket de **50 conjuntos** | ver abajo | se surfea |

> **El ganador nunca salta del testeo al escalado duro.** Siempre pasa por la pre-escala: su
> objetivo es verificar si el anuncio soporta una escala más dura.

### Cuándo ABO y cuándo CBO para testear
- **ABO** cuando se comparan **creativos distintos** uno contra otro: cada uno con su presupuesto.
- **CBO de testeo** solo para **variaciones de un ganador** (hooks, formato): misma estructura,
  presupuesto en la campaña, puede ser desde 3 anuncios.

### Pre-escala
- Entrada: ROAS ≥ 2 dos días seguidos + chequeo de falso ganador.
- **CBO Pocket:** 3-5 conjuntos idénticos (`Conjunto 1` … `Conjunto 5`), en cada uno 1-5 anuncios
  ganadores cableados a su **post ID** (conservan la prueba social). Presupuesto en la campaña,
  $30/día mínimo. Nombre: `PRODUCTO PAÍS CBO POCKET | ADn Gn - ADm Gm | DD-MM-AA`.
- **ABO Pocket:** 30 conjuntos idénticos a **$1,29/día** cada uno, mismo ganador con post ID.
  Nombre: `PRODUCTO PAÍS ABO ESCALADO | ADn Gn | DD-MM-AA`.
- **Se apaga si gastó el 70 % del precio del producto sin una venta.** Si pasa ese filtro, ROAS
  continuo con las reglas de `analisis.md`.
- Salida: ROAS > 1,8 durante 1-2 días. (Señal fuerte, si la hay: ~$200 gastados con ROAS ≥ 1,8.)

### Escalado duro
- **Cost Cap:** presupuesto en la campaña ($50/día base), puja *objetivo de costo por resultado*,
  **12 conjuntos** idénticos llamados `CONJUNTO $3` … `CONJUNTO $14`, cada uno con su cap. Nombre
  `PRODUCTO PAÍS COST CAP | ADn Gn | DD-MM-AA`.
- **ABO Cost Cap:** la misma escalera pero con **presupuesto por conjunto**: **8 conjuntos**
  `CONJUNTO $3` … `CONJUNTO $10`, **$10/día cada uno** (total $80/día), puja `COST_CAP` con su
  cap. Cada escalón gasta sí o sí, así que mide con gasto real hasta qué costo por compra aguanta
  el ganador (en la CBO Meta concentra el gasto en 2-3 escalones). No se surfea la campaña: la
  palanca es por conjunto. Nombre `PRODUCTO PAÍS ABO COST CAP | ADn Gn | DD-MM-AA`.
- **CBO Pocket agresiva:** la misma Pocket a $50/día. **ABO Pocket agresiva:** 50 conjuntos.
- **Surfear:** ROAS > 2 y > $10 gastados → presupuesto ×3; re-evaluar cada 90 min; baja de 2 →
  volver a la base. Techo $500/día.

### Cuentas: testeo y escalado separados
Pre-escala y escalado van en **otra cuenta publicitaria** que la de testeo, para que la escala no
canibalice a la ABO/CBO de donde salió el anuncio. Es una práctica de mentores de infoproductos,
**no una regla confirmada por Meta** — se presenta así. Un alumno arranca con **3-4 cuentas**
(al menos una de testeo y una de escalado).

---

## Los parámetros de montaje

| Parámetro | Regla |
|---|---|
| **Objetivo / evento** | **Siempre Ventas, evento Compra** del píxel. No se optimiza a otro evento. Si "no ve compras" al principio es porque todavía no recibió el evento, no un motivo para cambiarlo. |
| **Píxel** | El alumno **asegura que esté bien instalado en todas partes** (landing y checkout). Antes de montar, verificar que el píxel exista y esté activo; si no hay evento Compra, avisar y no cambiar el objetivo. |
| **Segmentación** | **Ninguna** (broad): sin intereses, sin edad, sin género. |
| **Países** | **Por idioma del producto.** Idioma de un solo país → ese país (italiano → Italia, rumano → Rumania, checo → Chequia). Idioma de varios países → la región filtrando por idioma (francés → Europa completa + idioma francés). Español → preguntar (LATAM + España es lo habitual, con exclusiones). Inglés → **preguntar siempre**. |
| **Ubicaciones** | **Manuales, sin WhatsApp y sin Audience Network.** (Spec exacto en `api-meta.md`.) |
| **Atribución** | **7 días clic / 1 día vista.** |
| **Nombres** | Campaña `PRODUCTO PAÍS \| GN \| ABO \| DD-MM-AA` (la fecha es la del arranque). Conjunto y anuncio: `ADn GN`. Variaciones de un ganador: `PRODUCTO PAÍS ADn Gn VAR \| GN \| CBO \| fecha`. El alumno da producto, país y número de grupo; la abreviación del producto se fija la primera vez y no cambia. |
| **Hora de arranque** | **Preguntar: 00:00 o 02:00** del día siguiente, hora de la cuenta. Recomendar 02:00 cuando el mercado está adelantado (Europa desde América): al despertar ya hay gasto y se frenan los conjuntos ineficientes antes de que se disparen. |
| **Creativos** | Videos o imágenes ya subidos a la biblioteca de la cuenta, o una URL pública. Un creativo por conjunto. |
| **Copys y títulos** | **Preguntar si los tiene.** Si no, **escribirlos**: texto primario persuasivo + título + descripción, a partir de lo que dice el anuncio (guion o video). CTA siempre **Más información**. |
| **URL de destino** | La da el alumno. Con tracker externo, la URL lleva sus parámetros (UTM). La mayoría no usa tracker: URL limpia. |
| **Presupuesto mínimo** | **$5 por conjunto** (ABO) · **$20 por campaña** (CBO de testeo). Si el alumno no llega, se **achica la tanda** (menos conjuntos), nunca el presupuesto por conjunto. |
| **Mejoras automáticas de Meta** | Las de contenido (Advantage+ creative) apagadas; "adaptar a la ubicación" puede quedar. El checkbox **Anuncios multianunciante** no tiene campo de API: el alumno lo destilda a mano en cada anuncio, antes de que arranque. |
| **Activación** | Conjuntos y anuncios **activos**; **la campaña queda PAUSADA** y la prende el alumno después de revisar. |

**Tres umbrales dependen del precio del producto** (por eso se pide al arrancar): techo de gasto
sin venta en testeo = **50 %** del precio · pre-escala sin venta = **70 %** del precio · y el ROAS.
