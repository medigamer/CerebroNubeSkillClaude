# El método de análisis — el árbol de decisión completo

Este es el criterio con el que Admin Supremo juzga cada conjunto de anuncios. Es la metodología
de Franco (Ancla y Luz), destilada de ocho sesiones de optimización dictadas en voz alta sobre
campañas reales. **Todo lo de acá se evalúa con datos que Meta trae solo.** Lo que dependa de
un tracker o de una pasarela externa está marcado como *extensión*.

La forma de usarlo: **se recorre en orden**. Cada paso o decide o pasa al siguiente.

---

## 0. Qué datos hacen falta

Por conjunto de anuncios, y por cada ventana de tiempo:

| Dato | Campo de Meta (nivel `adset`) |
|---|---|
| Gasto | `amount_spent` |
| Impresiones, clics | `impressions`, `clicks` |
| CPM, CTR, CPC | `cpm`, `ctr`, `cpc` |
| Visitas a la página (LPV) | `landing_page_view` |
| Pagos iniciados (IC) | `omni_initiated_checkout` |
| Compras y valor | `offsite_conversion_fb_pixel_purchase`, `offsite_conversion_fb_pixel_purchase_values` |
| ROAS | `purchase_roas` (o valor ÷ gasto) |
| Estado y presupuesto | `effective_status`, `daily_budget` |

**Ventanas:** `today`, `yesterday`, `last_3d`, `last_7d`, `maximum` (desde el inicio). Para las
reglas de "dos días seguidos" y "racha de ceros" hace falta además el **día por día**
(`time_increment: "1"` sobre `maximum`).

**Y tres datos que Meta no trae** (se preguntan una vez y se guardan en la configuración):
el **precio del producto**, el **mercado** (LATAM / Europa / anglo) y si usa un **tracker
externo** (Utmify u otro) o cobra por una **pasarela externa** (Hotmart u otra).

---

## 1. Orden: por gasto, de mayor a menor

Siempre. Donde hay más dinero en juego se decide primero. Vale para la lista de campañas y para
los conjuntos dentro de cada campaña. En una CBO también: se juzgan **los que pasaron el piso,
en orden de gasto**; los demás ni se miran.

---

## 2. Sanidad de los datos, antes de juzgar nada

### 2.1. ¿Los pagos iniciados están rotos?

Un IC en 0 **no** prueba nada por sí solo: puede ser real. Lo que delata el fallo es **una venta
sin pago iniciado** — no se vende sin pasar por el checkout.

| Visitas | IC | Ventas | Lectura |
|---|---|---|---|
| > 0 | 0 | 0 | El tracking **funciona**: nadie inició el checkout. El criterio de intención se aplica. |
| > 0 | 0 | ≥ 1 | **Imposible → el IC está roto.** Se descarta la métrica de intención **para toda la campaña**. |

La evidencia se lee **a nivel campaña**: si *un* conjunto vendió sin IC, a los demás conjuntos de
esa campaña ya no se les exige IC (aunque ellos no hayan vendido). Cuando el IC está roto, el
veredicto de un conjunto sin ventas sale de CPM / CTR / CPC solamente, y el informe lo avisa.

> Límite: esto se detecta cuando el píxel registra la compra pero no el `initiate_checkout`. Si
> el píxel **tampoco** ve la compra (checkout externo sin píxel), Meta muestra 0 ventas y no
> hay forma de saberlo desde acá → ver 2.2.

### 2.2. ¿El ROAS es confiable?

- **Con Utmify:** si el alumno usa Utmify, **tiene que estar conectado a Claude Code** y las
  ventas y el ROAS por conjunto se leen ahí — **mandan sobre Meta**. Meta subtrackea y además
  reparte mal las ventas entre anuncios de la misma campaña. Ver `api-meta.md` §7. Sin Utmify,
  todo se lee en Meta.
- **Con pasarela externa y sin tracker:** Meta puede mostrar ROAS 0 con ventas reales. Si las
  secundarias están sanas y el ROAS no cierra con ellas (CTR alto, CPC sano, visitas, IC y cero
  compras durante días), el conjunto se marca **NO DECIDIBLE por tracking** y **no se propone
  apagar por ROAS**. Se le pide al alumno el conteo de ventas de su pasarela para ese período.
- **Regla de fondo:** *un ROAS que sabemos incompleto no ejecuta.* Cuando la pasarela cuenta
  más ventas que el tracker o que Meta, la diferencia es tracking perdido, no ausencia de
  ventas, y el beneficio de la duda va al conjunto.

---

## 3. Conjunto CON ventas → se decide solo por ROAS

Si el conjunto tiene al menos una venta en la ventana amplia, **las secundarias y el IC no se
miran**. Venta > IC > secundarias, siempre.

### 3.1. La ventana que ejecuta es la más amplia que EXISTE

Nunca se decide con la foto de un solo día. Las ventanas 3d / 5d / 7d son "desde el inicio"
truncadas; **manda la más amplia que la campaña tenga**:

| Edad de la campaña | Ventana que ejecuta | Ejemplo |
|---|---|---|
| 1 día | la venta salva: **MANTENER** (venta > todo). El ROAS de un solo día no decide nada más; sin venta → paso 4 | vendió con $2,10 → queda |
| 2 días | **ayer + hoy** (= desde inicio) | vendió ayer, hoy nada, ayer+hoy 1,38 → **off** · vendió ayer, hoy nada, ayer+hoy 5,78 → **queda** |
| 3 días | **3d** | 3d < 1 → off |
| 5-7 días | **5d / 7d** | 3d 0,87 y 7d 1,50 → off · 3d ~1,00 y 7d > 2 → **queda** |
| más | 7d o desde inicio | ayer+hoy 1,85 pero 5d 2,51 → **queda** |

- El **3d detecta**, no ejecuta: un 3d flojo con 7d ≥ 2 se deja.
- **"Hoy en cero" no apaga nada** si la ventana amplia da ≥ 2.
- "Desde inicio" se lee **solo con los conjuntos prendidos**; los apagados no cuentan para
  juzgar la campaña.

### 3.2. Los umbrales de ROAS

| Situación | Acción |
|---|---|
| ROAS ≥ 3 en la ventana amplia | Perfecto, no tocar. |
| ROAS ≥ 2 sostenido | Se deja. |
| ROAS < 2 en la ventana amplia | **Apagar.** Sin redondeo: 1,98 está abajo. |
| ROAS 2,0-2,2 "a la raya" | Un día más **con sentencia**: si mañana baja de 2, off. |
| **Oscilador** (días positivos y negativos alternados, 7d ≥ 2) | Sentencia más dura: **7d < 2,5 → off**. |

### 3.3. Rachas de ceros

- **3 días consecutivos con cero ventas → apagar, sin excepción**, aunque el 7d y el desde-inicio
  den ≥ 2 (esos números son arrastre).
- En campañas **más jóvenes que 3 días**: **toda la vida del conjunto en cero → off** (2 días de
  cero en una campaña de 2 días = off).
- Un día suelto en cero no apaga nada.

### 3.4. Desoptimización

Racha de días buenos que amanece con muchas visitas y pocos IC → los anuncios se están
desoptimizando. No se apaga todavía: **se marca EN OBSERVACIÓN**, con pinta de muerte.

### 3.5. Falso ganador (antes de proponer escalar)

Curva de ROAS en **descenso monótono** día a día + ratio IC/LPV **degradándose** con visitas
intactas = muerto aunque pase el filtro de "≥ 2 dos días seguidos". Pedir los días
individuales antes de declarar candidato.

---

## 4. Conjunto SIN ventas → piso, secundarias, intención

### 4.1. El piso de gasto: nada se juzga antes

| Mercado | Piso (desde acá se decide) | Ventana de decisión |
|---|---|---|
| **LATAM / hispano** | **$2** | $2-$4 |
| **Europa / anglo** | **$2** (lo cómodo son $2,50-$3) | $2,50-$5 |

Debajo de $2 el conjunto queda **ESPERAR** y se relee a los $2-$2,50. Entre $2 y $2,50 en Europa
se decide **si el panorama es claro** (secundarias rotas, o todo sano); el conjunto dudoso espera
a los $2,50-$3. La ventana europea es más larga porque el CPM es más caro y $2 compran menos
data — pero no es un derecho adquirido: lo que ya se ve feo se ejecuta a los $2.

**Excepción — lo catastrófico ejecuta antes del piso.** CPM y CTR son señales *estructurales*:
no se corrigen con más gasto ($35,95 de CPM con $2 sigue en $34 con $3).

- **CTR 0 %** con más de ~80 impresiones (nadie hizo clic) → **off**.
- **CTR < 1 %** con más de ~100 impresiones → **off** ("no va a subir gastando 30 centavos más").
- **CPM catastrófico** (≥ ~$40 Europa; ≥ ~$65 Francia; ≥ ~$15 LATAM) → **off** en el acto.

### 4.2. Las métricas secundarias y sus bandas

| Métrica | Bueno | Flojo | Roto |
|---|---|---|---|
| **CTR** | ≥ 1,8 % | 1,0-1,8 % | < 1 % |
| **CPC** — *el árbitro* | < $0,40 cómodo · $0,40-0,55 pasa | $0,55-0,90 | **≥ ~$0,90-1,00** |
| **CPM** LATAM | < $4 | $4-10 | ≥ $15 |
| **CPM** Europa / anglo | < $9 ideal · < $20 aceptable | $20-30 | ≥ $30 (≥ $40 catastrófico) |
| **CPM** Francia (mercado caro) | < $20 preferido · < $25 aceptable | $25-30 (< $30 "sirve" solo con venta) | ≥ $30 · ≥ $65 absurdo |

Solo el CPM cambia por mercado. CTR y CPC son iguales en todos lados.

**El CPC es el árbitro.** Ni un CTR alto (7,95 % con CPC $1,00 → off) ni un CPM bajo (CPM bueno
con CTR < 1,8 y CPC $0,87 → off) salvan un CPC roto. El perdón de un CPM alto se cobra en el
CPC: CPM $14,89 con CPC $0,20 → se perdona; CPM $26 con CPC $0,89 → off.

**Cuántas fallan, y cuál, decide (junto con el IC de 4.3):**

| Secundarias fuera de banda | Sin pago iniciado (o IC roto) | Con ≥ 1 pago iniciado |
|---|---|---|
| **0** | Tramo hasta $6 (techo 4.4) | Tramo hasta $6 |
| **Solo el CPC flojo** ($0,55-0,90; CTR y CPM sanos) | **Tramo corto a $4** | Tramo a $5 |
| **CTR o CPM flojo** (con o sin CPC) | **Off** | Tramo a $5 (hasta dos flojas) |
| **2 flojas** | **Off** | Tramo a $5 |
| **3 flojas** | Off | Off |
| **1 rota** (CPC ≥ ~$0,90-1 o CPM catastrófico) | **Off** | **Off** — solo la venta salva eso |

Casos que fijan la tabla: CPM $13 · CTR 2,08 % · **CPC $0,71** · 0 IC → tramo a $4; el mismo
CPC $0,71 con **CPM $28** → off. CPM $21 flojo + CPC $0,51 + 0 IC → off (*"si hubiese tenido
algún pago iniciado lo dejaba"*). CTR 1,71 % flojo con CPM $5 y CPC $0,35 perfectos + 0 IC →
off. CPM medio alto + CPC "más o menos" + **1 IC** → tramo a $4-5.

### 4.3. Intención: pagos iniciados / visitas a la página

Se aplica solo si el IC no está roto (2.1). Con IC roto, el conjunto se decide por 4.2 y se avisa.

| IC / LPV | Lectura |
|---|---|
| **≥ 25 %** | Hay intención. Compra tramo hasta $5 aunque no haya venta. |
| **15-30 %** con secundarias buenas | Tramo corto (~$5). El 25 % no es un corte seco. |
| **< 15 %** con más de ~10 visitas | Tráfico no calificado → **off**, aunque CPM/CTR/CPC estén perfectos. |
| **0 IC** + cualquier secundaria floja | **Off.** |
| **1 IC** + una secundaria floja | Compra tramo ($4-$5). El IC es el desempate en la zona mediocre. |
| **1 IC** + secundarias rotas (CPC ≥ $1, CPM catastrófico) | **Off.** El IC no salva eso; solo la venta. |

Con pocas visitas (< 10) el ratio no significa nada todavía: se usa como desempate (0 vs 1),
no como porcentaje.

**Desempate cuando TODOS fallan:** si en una tanda ningún conjunto tiene intención, no se apaga
la tanda entera: **el mejor por secundarias** se deja llegar a ~$4 a prueba. Sobreviven el que
vendió y ese.

### 4.4. El techo de gasto sin venta: renovable, y con un máximo

- El permiso no es un número fijo: **se renueva por tramos mientras las secundarias aguanten**
  ($4 → $5 → $6). Al llegar al techo se mira: ¿siguen sanas? → un tramo más; ¿se degradaron? → off.
- **El tramo se calibra por la calidad de las métricas:** todo sano → $6; con una floja → $5.
- **Un permiso concedido no se reabre a mitad de camino**: pasar por delante de un conjunto con
  permiso vigente no es ocasión de re-decidir. Lo reabre la degradación de métricas, no el avance
  del gasto.
- **Máximo absoluto sin venta = 50 % del precio del producto**, y solo con muy buenas métricas.
  Para un producto de ~$15-17 son $7-$8; **nunca se cruzan**.
- Un conjunto sin ventas en $15 no es una decisión difícil: es una vigilancia que falló. Al
  revisar una cuenta, buscar ese patrón (gasto alto + cero ventas + secundarias flojas) primero.
- **El gasto no apaga solo: apaga el gasto sin métricas que lo justifiquen.**

---

## 5. CBO (presupuesto en la campaña)

- Mismas reglas. Se ordena por gasto y se juzgan **solo los conjuntos que pasaron el piso**; los
  que están debajo de $2,50 ni se evalúan ni se apagan.
- El reparto es desparejo, no unipersonal: puede concentrarse en uno, pero no hay que asumirlo.
- **Apagar es redirigir presupuesto**: el presupuesto del conjunto apagado fluye al ganador. Es
  una palanca activa, no solo un corte.
- **CBO Pocket / pre-escala** (ganadores ya validados) es **más paciente** que la ABO de testeo:
  las secundarias buenas compran más tiempo (hasta el 50 % del precio). Y su corte propio: **si
  la pre-escala gastó el 70 % del precio del producto sin una venta → off**; si pasa ese filtro,
  se sigue con ROAS continuo.
- Con $1,50 gastados en la campaña entera no hay decisión.

---

## 6. La campaña

- Si al apagar el último conjunto la campaña queda vacía → **se apaga la campaña**.
- Si ningún conjunto prendido vendió nunca (desde inicio) → **se apaga la campaña**.
- Al día 1 sin ventas, la campaña se lee conjunto por conjunto (paso 4); no se juzga en bloque.

---

## 7. Candidatos a escalar

**ROAS ≥ 2 dos días individuales seguidos** (mejor si viene subiendo) + chequeo de falso ganador
(3.5). Se nombran en el informe como **CANDIDATO A ESCALAR**; el escalado se monta con el
pipeline de `estructuras.md` (pre-escala obligatoria).

---

## 8. Revisar también los apagados

Un conjunto apagado cuyo **7d sigue ≥ 2** se **re-prende a prueba con sentencia de $4**: gasta
~$4 sin venta → off definitivo. Vale incluso para apagados por racha de ceros o falso ganador.
Encontrarle a alguien un anuncio que apagó por error es lo que se busca activamente en cada
corrida: por eso se piden también los conjuntos apagados.

---

## 9. Presupuesto en ABO (escalado vertical)

Base = la de la tanda ($5 / $7). Un conjunto que va muy bien 2-3 días se puede subir a nivel
conjunto (ej. $20). Cuando decae (ROAS ~2 a 5 días), **se vuelve a la base — no se apaga**.
Desescalar no es matar.

---

## 10. Zona gris: se declara, no se resuelve

ROAS 1,8-2,2 en la ventana amplia, ventana corta y larga en desacuerdo, intención justo en el
borde, o sospecha de tracking: **la skill no decide**. Presenta las dos lecturas y lo marca
como criterio del operador. Con dinero real, forzar una regla en un caso ambiguo quema anuncios
buenos.

---

## Los estados que puede recibir un conjunto (exactamente uno)

| Estado | Cuándo |
|---|---|
| 🔴 **OFF** | Cualquier regla de apagado de arriba. |
| 🟢 **MANTENER** | Ventas con ROAS ≥ 2 en la ventana amplia. |
| 🟠 **TRAMO hasta $X** | Sin ventas, pero las métricas compran tiempo. Siempre con el número del techo. |
| ⚪ **ESPERAR** | No llegó al piso y nada catastrófico. Se relee a $2-$2,50. |
| 🔵 **CANDIDATO A ESCALAR** | ≥ 2 dos días seguidos y pasa el falso ganador. |
| 🟣 **REACTIVAR A PRUEBA** | Apagado con 7d ≥ 2. Sentencia de $4. |
| ⚫ **EN OBSERVACIÓN** | Desoptimización o "a la raya" con sentencia. |
| 🟡 **ZONA GRIS** | Lecturas en desacuerdo. Se presentan las dos. |
| ⛔ **NO DECIDIBLE** | Tracking roto o ROAS implausible. Se pide el dato que falta. |
