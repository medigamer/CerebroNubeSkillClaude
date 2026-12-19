# El método de la investigación — qué se apaga, qué se queda, qué se escala

Este es el árbol de decisión que aplica `scripts/cruce.py`. Lo que el script no puede ver está en § 9 y lo juzga
quien corre la skill, con estos mismos criterios. Umbrales en `investigador-supremo.json → umbrales` (defaults entre paréntesis).

## 0. Las ventanas y los datos

- **Gasto:** conector de Meta. `last_7d` **no incluye hoy**; «7 d + hoy» (= `8d`) es la ventana que ejecuta. El día por
  día (`time_increment: "1"`) da la serie de gasto y compras del píxel por conjunto hasta ayer; hoy sale de `today`.
- **Ventas reales:** por campaña / conjunto / anuncio con las mismas ventanas: `8d` (hoy y 7 días antes), `hoy`,
  `ayer`, `anteayer` y `30d` (madres). Días de negocio en el huso de la config (`utc_offset`).
- **Una sola fuente por entidad:** si dos fuentes traen ventas del mismo id, vale la primera de `fuentes.prioridad`.
- **Ventas por tienda sin UTM** (IsMyCheckout, impultienda `sin_utm`) se acreditan a la campaña configurada en
  `fuentes.tiendas_campana` (id o fragmento del nombre). Sin mapeo, quedan fuera y se declara.
- **Monedas:** todo a USD con `fx_usd` por cuenta o un tipo fijo aproximado. Sirve para decidir, no para contabilidad.
- **Edad:** días desde `start_time` (o `created_time`) incluyendo hoy. Madres: horas desde el arranque.
- **Surfeado:** conjunto con `daily_budget` > `presupuesto_base` (7) × 1,05.
- **Hora del corte:** «hoy» es un día parcial. En la racha, hoy cuenta como «sin venta» solo si el conjunto ya gastó
  `gasto_min_hoy` (USD 3); antes de eso la racha se lee desde ayer. En las madres, «hoy ≥ ayer» exige ≥ USD 5 de gasto
  hoy; un corte de las 9 de la mañana compara medio día contra un día entero y el informe lo dice. La relectura que
  mejor decide es la de la tarde-noche del negocio.
- **La «base» de un producto** = su conjunto ABO vivo con mejor ROAS real 8 d y ≥ 2 ventas (surfeado o no, de cualquier
  edad). Si el producto tiene un solo conjunto, ese es la base.

## 1. Sanidad antes de juzgar (se escribe en el informe, bloque 7)

- **Píxel en 0 con ventas reales** en una campaña → ahí solo vale la tienda; ninguna racha se lee por píxel.
- **Píxel subcontando:** una campaña con ventas reales en un día en que el píxel marca 0 en todos sus conjuntos → la
  racha de sus conjuntos no se lee por píxel (sin veredicto de racha hasta tener la venta por conjunto y por día).
- **Campañas con gasto ≥ 20 y 0 ventas en todas las fuentes** → ¿UTM/sck rotos? ¿tienda no volcada? ¿o no vende? Se
  listan; se apagan solo por las reglas de «sin ventas» (§ 4), nunca por «ROAS 0» de una fuente que puede faltar.
- **Hotmart sin sck:** se cuentan en el total del producto, no se acreditan a ningún anuncio; se dice cuántas son.
- **Conjuntos activos sin gasto en 8 días:** no deciden nada; se listan para revisar la entrega.
- Lo que falte del volcado (una ventana, una cuenta, la serie diaria) se declara y lo que dependía queda sin juzgar.

## 2. Orden y prioridad de las reglas por conjunto (ABO)

Se evalúan en este orden; la primera que aplica decide. Estados posibles: OFF · OBSERVACIÓN · BASE · MANTENER · SURF ·
TRAMO hasta $X · ESPERAR · NO DECIDIBLE · SIN ENTREGA · CBO (se juzga la campaña).

1. **Sentencia cumplida:** estaba EN OBSERVACIÓN con sentencia para hoy y hoy no vendió → **OFF**.
2. **Producto × mercado DESCARTAR** (§ 6) → **OFF** todos sus conjuntos, de cualquier edad.
3. **Racha de ceros** (§ 3): 3 días sin venta → OFF · 2 días + métricas feas → OFF · 2 días + ROAS real < 1 con
   ≥ USD 15 → OFF · 2 días con métricas sanas → **OBSERVACIÓN** (sentencia: sin venta mañana, off).
4. **Con ventas, desde el día de juicio (4) y por encima del piso (USD 2):**
   - surfeado: no se apaga por ROAS amplio. OFF solo si su ROAS 8 d < 1,5 **y** la campaña a base 3 d < 1,9. Si no, **SURF**.
   - sin fuente real: **NO DECIDIBLE** (el ROAS del píxel no ejecuta).
   - ROAS real 8 d < 1,5 → **OFF**.
   - 1,5 ≤ ROAS < 1,9 → **BASE** si es el mejor conjunto ABO vivo del producto (≥ 2 ventas); si no, **OFF**.
   - ≥ 1,9 → **MANTENER**.
5. **Sin ventas:** catastrófico (CTR 0 con ≥ 300 imp · CPC ≥ 1 con ≥ 3 clics · CPM ≥ 60) → OFF antes del piso ·
   < USD 2 de vida → ESPERAR · dos secundarias flojas → OFF · llegó al 50 % del precio (si hay `productos.precios`) → OFF ·
   día 4+ con ≥ USD 4 y nunca vendió → OFF · si no → **TRAMO hasta $X** (4 → 5 → 6 → 8 → 10 → 14, nunca más que el techo).
6. **Con ventas pero joven (< día 4):** MANTENER (u OBSERVACIÓN si lleva 2 días en cero).

**Bandas de las secundarias** (`umbrales`): CTR ≥ 1,8 % · CPC < 0,55 (≥ 1 = roto) · CPM < 30 (≥ 60 = catastrófico) ·
IC/LPV ≥ 25 % con ≥ 15 visitas. *Feas* = una catastrófica o dos flojas.

## 3. La racha de ceros: con qué se lee

En orden de preferencia:
1. **Ventas reales del conjunto por día** (fuentes que las traen: Hotmart, IsMyCheckout, CSV; impultienda si se volcó
   `conjunto_hoy/ayer/anteayer`). Es la lectura que ejecuta.
2. **Ventas reales de la campaña por día** si la campaña tiene **un solo conjunto activo**.
3. **Píxel por día**, solo si la campaña no está subcontando (§ 1). Un OFF por racha leída con el píxel sale marcado
   **«confirmar en la tienda»** y no se ejecuta sin esa lectura (`propuesta.json → segunda_pasada` lista las tiendas).
Un día cuenta como «en cero» solo si tuvo gasto > 0 (hoy: ≥ `gasto_min_hoy`) y 0 ventas; un día sin gasto no corta la
racha ni la suma. El informe dice con qué se leyó cada racha (`racha por real / campana / px`). Las tiendas que no están
en la segunda pasada son las que ya se leyeron por venta real o por campaña de un solo conjunto: no hace falta volver a volcarlas.

## 4. CBO que no es madre (pre-escalas, Pocket, Cost Cap): se juzga la campaña

- Día ≥ 2 con ≥ USD 50 y ROAS real < 1,5 → **APAGAR** (una pre-escala que no arranca no se deja «aprender»).
- Día ≥ 4 con ROAS real < 1,9 → **APAGAR**.
- Día 1 sin venta con métricas feas y ≥ USD 10 → **APAGAR**; sin venta con métricas sanas → **TRAMO**.
- Si no → **MANTENER** con sus números. Sus conjuntos no reciben veredicto propio.

## 5. CBO madre (1 campaña · 1 conjunto · 5-10 anuncios): se juzga la CAMPAÑA

| Momento | Estado | Qué se hace |
|---|---|---|
| < 48 h, ROAS real desde el arranque ≥ 0,7 **o** métricas aceptables | **NO TOCAR** | ni presupuesto ni anuncios, aunque vuele |
| < 48 h, ≥ USD 10, ROAS < 0,7 **y** métricas feas | **APAGAR (corte temprano)** | |
| ≥ 48 h, 3 d ≥ 2 **y** hoy ≥ 2 **y** hoy ≥ ayer (con ≥ USD 5 hoy) | **SUBIR 30 %** | `daily_budget` × 1,3; anotar `estado.py madre-subida` |
| ≥ 48 h, 3 d ≥ 2 pero hoy cae contra ayer | **MANTENER** | |
| ≥ 48 h, 3 d < 2 | **BAJAR 30 %** | × 0,7; anotar `estado.py madre-bajada`; releer a las 48 h |
| 48 h después de bajar | ≤ 1,5 **APAGAR** · ≥ 1,9 **SIGUE** (limpiar la bajada) · entre medio **ZONA GRIS** | |
| **≥ 50 ventas en el conjunto** (reales 30 d; si no hay, píxel de vida) | **PODAR** | apagar solo los anuncios con ≥ 10 % del gasto del conjunto y 0 ventas; con < 50, ninguno |

- «3 d» = ROAS real de hoy + ayer + anteayer juntos. «Desde el arranque» = 8 d si tiene ≤ 8 días, si no 30 d.
- **0 ventas reales con fuentes volcadas es una lectura real** (ROAS 0), no NO DECIDIBLE: la madre joven sigue en
  NO TOCAR salvo corte temprano. NO DECIDIBLE solo si no hay ninguna fuente volcada, o si el píxel ve compras que
  ninguna fuente trae (UTM/sck rotos o tienda sin volcar: se arregla el volcado, no se decide).
- Dentro de una madre rentable no se apaga ningún anuncio por rendir mal: que Meta concentre el gasto en 2-3 es lo esperado.
- Si el usuario tiene un robot que surfea las madres, el informe lo dice y no duplica la subida; si el robot está caído,
  la subida se propone a mano.

## 6. Producto × mercado (todas sus campañas activas juntas, 8 d)

- < día 4 o < USD 30 → **sin veredicto** (se informa).
- ROAS ≤ 1,5: **DESCARTAR** solo si además la base (conjuntos ABO sin surf) ≤ 1,5 **y** 3 d < 1,5. Si la base o los 3 d
  dan ≥ 1,9 → **BASE SOLA (lo hunde el surf / una pre-escala)**. Si no → **EN EL CORTE: base sola; si mañana sigue ≤ 1,5, descartar**.
- 1,5 < ROAS < 1,9 → **BASE SOLA, sin renovar** (se queda el mejor conjunto, no entran tandas nuevas).
- ≥ 1,9 → **OK**.
- DESCARTAR arrastra a OFF todos sus conjuntos y, si el usuario tiene un registro de productos (cerebro, planilla u otro),
  se propone marcarlo ahí (`extensiones` de la config). Un descarte con < 2 días, < USD 30 o checkout roto no cuenta.

## 7. Campañas

- Si todos sus conjuntos activos quedan OFF (los SIN ENTREGA no la mantienen viva), o no tiene ninguno activo →
  **apagar la campaña**.
- Una campaña CBO apagada por § 4 va en la misma lista con su presupuesto (es lo que libera).

## 8. Totales (bloque 1 del informe)

Dos lecturas, las dos en el informe: **lo vivo** (conjuntos ABO activos + campañas CBO, 8 d) es la que se compara con
lo apagable y con lo que queda; **a nivel campaña** incluye lo que gastaron conjuntos ya apagados dentro de la ventana
(es el gasto total de la semana, no lo que corre hoy). **Presupuesto liberado por día** = suma de `daily_budget` de lo
apagado. Los TRAMO llevan techo pero nadie lo ejecuta solo: la corrida siguiente los relee y los apaga si lo pasaron sin vender.

## 9. Lo que el script no ve (se juzga a mano, con número)

- **Surf de días anteriores** que ya volvió a base: el ROAS 8 d sigue hundido; mirar `adset <filtro>` (serie diaria) y
  los 3 d de la campaña antes de confirmar un OFF por ROAS en un producto EN EL CORTE o BASE SOLA.
- **Pre-escala que hunde el producto:** si sin la CBO el producto da ≥ 1,9, apagar la CBO y dejar la base, no descartar.
- **Campañas de ayer** con 1-2 ventas a USD 15-30: son día 1-2, se informan sin veredicto; solo caen por catastrófico.
- **Madres en el borde** (ROAS 0,6-0,8 a < 48 h con IC sano): NO TOCAR y releer a las 48 h; decirlo con hora.
- **Conjuntos «confirmar en la tienda»:** no se ejecutan sin la venta por conjunto y por día.
- **Precio del producto** (techo del 50 % sin venta): si no está en `productos.precios`, el techo no aplica y se dice.
- **Dos corridas el mismo día:** la segunda solo relee lo que quedó en observación y las madres; no reabre lo apagado.
- **Lo apagado con 7 d ≥ 2** (revisar los apagados): si aparece, se ofrece reactivar a prueba con sentencia de USD 4.

## 10. Lo que queda para mañana (último bloque del informe)

Observaciones con su sentencia (fecha), madres con relectura (hora), productos EN EL CORTE, segunda pasada pendiente,
fuentes que fallaron. La corrida siguiente arranca leyendo esto.
