# Masterprompt — Caza automática de infoproductos ganadores (versión con entrevista)

**Cómo usarlo (para el estudiante):**
1. Tené conectado en Claude el **conector oficial de Meta Ads** (con al menos una cuenta publicitaria).
   Es el que busca en la Biblioteca de Anuncios: solo lectura, no toca tus campañas.
2. Abrí **Claude Code en la app de escritorio**, en una sesión nueva **parada en la carpeta donde querés
   que vivan tus cazas** (las tareas programadas corren en la carpeta de la sesión que las crea).
3. Copiá **TODO este archivo** desde `=== INICIO DEL PROMPT ===` hasta la última línea (incluidos los
   apéndices: son los archivos que Claude instala, no hace falta ningún zip) y pegalo en el chat. Claude
   te va a hacer **tres preguntas** (mercados, horario, nichos a excluir) y después instala todo solo.

---

=== INICIO DEL PROMPT ===

Instalá y programá el **programa de caza automatizada de infoproductos ganadores**. **No necesitás
ningún zip ni carpeta externa: todos los archivos del kit vienen al final de este mensaje, en los
APÉNDICES, cada uno con su ruta.** Si un paso dice «del kit», es el apéndice con ese nombre; lo escribís
en disco con la herramienta Write, en UTF-8, textual. Nunca resumas, reconstruyas ni inventes un archivo
que está en los apéndices. Trabajás en Windows con rutas absolutas. **Antes de instalar nada, hacme la entrevista
de abajo** (tres preguntas, de a una, con `AskUserQuestion`). Todo lo que no se pregunta toma el default
de la sección «Defaults» y me lo avisás en el cierre. Nunca sobrescribas un archivo mío que ya exista:
si existe, dejalo y avisá.

## ENTREVISTA (las tres preguntas, en este orden)

**Pregunta 1 — Mercados.** «¿En qué mercados querés que se cace? Elegí uno o varios.» Opciones
(selección múltiple): `Anglo (US, GB)` · `Brasil (BR)` · `Hispano (MX, CO, AR, PE, CL, BO, EC, GT, ES)`
· `Otro (decime los países en ISO-2)`. Si elijo «Otro», pedime los países y armá una sesión por bloque
que te dé. **Máximo 4 sesiones.** Después, para cada mercado elegido, una sola pregunta corta: «¿Vendés
ahí (`destino`) o solo lo espiás para llevar la oferta a otro lado (`fuente`)?». Si ningún mercado queda
como `destino`, preguntame a qué países llevo los ganadores (los «destinos») — es a donde apunta el
veredicto de cada tarjeta.

**Pregunta 2 — Horario.** «¿A qué hora y qué días querés que corran las sesiones?» Opciones: `06:30 todos
los días` (recomendada) · `06:30 lunes a viernes` · `Otra hora/días (decímelos)`. Todas las sesiones corren a
la misma hora, en paralelo, en mi hora local.

**Pregunta 3 — Nichos excluidos.** «¿Qué nichos NO querés que se busquen nunca? Decímelos separados por
coma (ej. `recetarios, apuestas, criptomonedas, adelgazar`). Si no querés excluir ninguno, decí
"ninguno".» Lo que yo nombre acá **queda excluido de forma permanente y directa**: no se pregunta, no
se discute, no se "revisa más adelante". Normalizá cada nicho a un slug `kebab-case` sin acentos y
guardá también la palabra tal como la escribí.

Terminada la entrevista, mostrame en 5 líneas lo que entendiste (sesiones con países y rol, destinos,
horario, nichos excluidos) y seguí **sin esperar confirmación**.

## DEFAULTS (no se preguntan)

- **Cómo me llamo:** «el dueño» (si en el chat ya dije mi nombre, usalo).
- **Carpeta de trabajo:** la carpeta donde está abierta esta sesión.
- **Tipo de producto:** infoproducto digital de bajo ticket (PDF, guías, plantillas, planners, mini-cursos
  grabados).
- **Exclusiones de formato (siempre, además de mis nichos):** marca personal (la cara del dueño vende),
  producto físico cuyo mecanismo es el objeto, servicios, mentorías y cursos en vivo.
- **Nichos semilla:** ninguno — las sesiones arrancan en modo A (huella) y llenan la cola solas.
- **Tarjetas por mercado y por día:** máximo 2. **Vara:** 10 ads con 7+ días activos de un mismo
  page_id. **Domingo:** mantenimiento de la cola. **Modelo:** Opus 5.5. **Idioma de las tarjetas:**
  español. **Bypass de permisos:** no.

## CÓMO SE APLICAN LOS NICHOS EXCLUIDOS (regla dura, en tres lugares)

Un nicho excluido es un `🔴` del dueño y se escribe en **los tres** lugares; si falta en uno, la
instalación no está terminada:

1. **`cazas/cola.md`, tabla «El árbol»:** una fila por nicho excluido:
   `| <slug> | — | todas | 🔴 | — | **EXCLUIDO por el dueño en la instalación: no se busca, no se perfora, no se agrega como hijo** |`.
2. **`cazas/descartados.md`:** una fila por nicho:
   `| (nicho entero: <palabra tal como la dije>) | — | <slug> | todos | excluido por el dueño en la instalación | 🔴 permanente | <fecha de hoy> |`.
3. **El prompt de cada sesión programada:** en `{{EXCLUSIONES}}` va el texto de las exclusiones de
   formato **más** «y los nichos excluidos por el dueño: <lista de slugs>». Y agregá, justo debajo de la
   línea «Qué no se trae nunca», este párrafo literal:

   > **Nichos excluidos por {{DUENO}} (no se negocian):** <lista>. No generes keywords de esos nichos, no
   > los perfores en modo B aunque estén en la cola, no los sigas en modo C, y si uno emerge en modo A
   > (huella) **no lo agregues a la cola ni lo menciones como señal**: se ignora. Un anunciante cuya
   > oferta cae en un nicho excluido no va a la bandeja aunque pase la vara.

Si en la pregunta 3 dije «ninguno», los tres lugares quedan sin filas y el párrafo no se agrega.

## INSTALACIÓN (en orden, después de la entrevista)

### 0. Chequeos previos
- Cargá con ToolSearch `create_scheduled_task` (MCP `scheduled-tasks`). Si no existe, pará y decime que
  las tareas programadas solo corren en Claude Code de la app de escritorio.
- Buscá con ToolSearch `ads_library_search` (conector de Meta) y verificá que responda el navegador
  integrado de la app (herramientas `Claude_Browser`) o Claude in Chrome. Si falta alguno, instalá igual
  y avisámelo al final con cómo conectarlo: sin ellos las sesiones no corren.

### 1. La skill `cazar`
Escribí los apéndices **A1** (`SKILL.md`) y **A2** (`referencias\modos-y-bandeja.md`) en
`%USERPROFILE%\.claude\skills\cazar\`. Si la carpeta ya existe (tengo una versión anterior de `cazar`),
antes hacé un respaldo al lado (`cazar-respaldo-<fecha>`) y después reemplazala por la de los apéndices:
las sesiones programadas necesitan **exactamente** esta versión, con `referencias\modos-y-bandeja.md`
como archivo aparte. No la edites.

### 2. Los archivos de la carpeta de trabajo
Escribí los apéndices **B1–B7** en mi carpeta de trabajo, cada uno en la ruta que indica su título
(`cazas/`, `RAW/cazas-auto/`, `wiki/estrategias/`), y reemplazá **todos** los `{{...}}`:
- `{{DUENO}}` · `{{MAX_TARJETAS}}` → 2 · `{{VARA}}` → «cohorte de **10 o más** ads con 7+ días activos de
  un solo page_id» · `{{TIPO_PRODUCTO}}` · `{{EXCLUSIONES}}` (formato + nichos excluidos) · `{{DESTINOS}}`.
- `{{SESIONES}}` → códigos de sesión separados por « · ». `{{SESIONES_DETALLE}}` → una frase por sesión
  con países y rol.
- `{{MARCADORES}}` (bandeja) → una línea por sesión:
  `<!-- TARJETAS-<SESIÓN>: la sesión <SESIÓN> inserta sus tarjetas del día justo debajo de esta línea -->`,
  con una línea en blanco entre marcadores.
- `{{NODOS}}` (cola) → las filas `🔴` de los nichos excluidos (sección de arriba). Si no hay, una fila
  `| (vacío: las sesiones arrancan en modo A) | | | | | |`.
- `{{EXCLUSIONES_FILAS}}` (descartados) → las filas de los nichos excluidos; si no hay, borrá la línea.
- `{{ROTACION}}` (cola) → la tabla del paso 4.
- `CLAUDE-fragmento.md` no se copia como archivo: se **agrega al final** del `CLAUDE.md` de mi carpeta
  (si no existe, se crea con ese contenido). Nunca reescribas un `CLAUDE.md` existente.
- Si no hay `log.md`, crealo con `# Log`. Agregale al final:
  `## [<fecha de hoy>] caza | Programa de caza automatizado instalado desde el kit — nichos excluidos: <lista o «ninguno»>`.
- Al terminar, buscá `{{` en toda la carpeta de trabajo: no puede quedar ninguno.

### 3. Esfuerzo
En `<carpeta de trabajo>\.claude\settings.local.json` dejá `"effortLevel": "high"` (si existe, agregá la
clave sin tocar el resto).

### 4. La rotación de modos
Tres modos: **A huella** (descubrir por formato) · **B perforar** (bajar un nicho un nivel) · **C
operadores** (seguir fábricas y la agenda de re-caza). Lunes a sábado, la sesión 1 hace A B C A B C; la
sesión 2 corre la secuencia un lugar (B C A B C A); la 3 dos lugares (C A B C A B); la 4 igual que la 1.
El sábado, «C operadores» se escribe «C agenda». Domingo: «lint de la cola: nodos sin tocar >30 d, 🟡
vencidos, re-mediciones con fecha cumplida, y nada más». Los días excluidos en la pregunta 2 no llevan
modo. Armá la tabla `| Día | <sesión 1> | <sesión 2> | … |` para la cola.

### 5. Las tareas programadas (una por sesión)
Para cada sesión de la pregunta 1:
1. Tomá el cuerpo del apéndice **C1** (`tareas/plantilla-sesion.md`), sin el comentario inicial y **sin** la
   sección «Bloques por mercado» (el prompt termina en «Mensaje final del chat»), y reemplazá: `{{SESION}}` · `{{SESION_MIN}}`
   · `{{NOMBRE_MERCADO}}` · `{{CARPETA}}` · `{{SKILL}}` (ruta real de `%USERPROFILE%\.claude\skills\cazar`)
   · `{{DUENO}}` · `{{OTRAS_SESIONES}}` («Trabajás en paralelo con las sesiones X e Y, que corren a la misma
   hora.» o vacío) · `{{TIPO_PRODUCTO}}` · `{{EXCLUSIONES}}` · `{{PAISES_JSON}}` (ej. `["US","GB"]`) ·
   `{{ROL}}` («destino y fuente» o «fuente: el veredicto de cada tarjeta dice a cuál de mis mercados se
   lleva») · `{{DESTINOS}}` · `{{ROTACION_SESION}}` (la columna de esa sesión en una línea) · `{{DOMINGO}}`
   · `{{MERCADO_ARG}}` (`en` si son US/GB, `br` si es BR, `es` si es el bloque hispano; si no, los ISO-2
   separados por coma) · `{{PRESUPUESTO}}` («45-60 minutos») · `{{MAX_TARJETAS}}` · `{{VARA}}` · `{{IDIOMA}}`.
2. Agregá el párrafo de **nichos excluidos** debajo de «Qué no se trae nunca» (sección de arriba).
3. En `{{REGLAS_DEL_MERCADO}}` pegá el bloque de «Bloques por mercado» del apéndice **C1** que corresponda
   (BRASIL, HISPANO, ANGLO o GENÉRICO). Si la sesión mezcla mercados, pegá los que apliquen.
4. Verificá que el prompt no tenga ningún `{{`.
5. Creá la tarea con `create_scheduled_task`: `taskId` = `caza-auto-<sesión en minúscula>`, `title` =
   `Caza automática · <SESIÓN> (<nombre del mercado>)`, `description` = «Sesión diaria de caza (<países>):
   corre /cazar en el modo del día y deja hasta 2 tarjetas en cazas/bandeja.md», `cronExpression` con la
   hora y los días de la pregunta 2 (06:30 todos los días = `30 6 * * *`; lunes a viernes = `30 6 * * 1-5`),
   `prompt` = el texto armado.
6. Abrí `%USERPROFILE%\.claude\scheduled-tasks\<taskId>\SKILL.md` y agregá en el frontmatter, debajo de
   `description:`, la línea `model: claude-opus-5-5`. Verificá con `list_scheduled_tasks` que las tareas
   estén activas y con el horario correcto.

### 6. Permisos
Lanzá cada tarea una vez ahora con `run_scheduled_task` y decime que vaya a la sección **Scheduled** de
la barra lateral, abra cada corrida y apruebe con «Always allow» el conector de Meta, el navegador y
las lecturas/escrituras de la carpeta. Si no, la primera corrida programada se queda esperando un permiso.

### 7. Cierre (corto)
En pocas viñetas: qué quedó instalado y dónde; las tareas con su horario; los nichos excluidos y dónde
quedaron escritos; que corren **mientras la app esté abierta**; qué falta que haga yo (conector,
permisos); y cómo se usa:
- cada mañana quedan hasta 2 tarjetas por mercado en `cazas/bandeja.md` y en el chat de cada tarea;
- una vez por semana digo **«procesá la bandeja»** y decido cada tarjeta con palabras: `Idea` · `tirar` ·
  `re-cazar <fecha>` · `profundizar`. No edito la bandeja a mano;
- para excluir un nicho nuevo digo **«excluí el nicho X»** y Claude lo escribe en los tres lugares (cola,
  descartados y los prompts de las tareas);
- si cambio de cuenta de Claude, las tareas dejan de correr: se vuelven a crear con el mismo `taskId` y se
  restaura el `SKILL.md` de cada una.

---

# APÉNDICES — los archivos del kit (Claude los escribe textual, en UTF-8, en la ruta de cada título)

Cada apéndice va entre una línea de cinco acentos graves de apertura y otra de cierre. El contenido es literal:
los `{{...}}` se reemplazan según las instrucciones; todo lo demás se copia tal cual.

## Apéndice A1 — `%USERPROFILE%\.claude\skills\cazar\SKILL.md`

`````markdown
---
name: cazar
description: Busca productos winner en Facebook Ads Library y te trae los mejores anunciantes (cohorte de 30+ ads con 7+ días corriendo en el país cazado). Barre mercados anglo, brasileño, europeo y —como mercado FUENTE— el hispano. Acepta embudos VSL/TSL/quiz/checkout y también WhatsApp/Messenger (oferta reconstruida desde el copy). Usar cuando el usuario dice "cazar", "buscar winner", "buscar whales", "analizar nicho", "espiar ads", o cuando la corre el programa de caza automatizado (modo bandeja).
---

# Cazar winners en Ads Library

Skill autónoma. El argumento es el **nicho o keyword** a investigar (ej: "recetas keto", "IA para abogados"), o bien un **nodo de la cola** cuando la corre el programa automatizado. Corre sola y devuelve la shortlist en el chat; en **modo bandeja** (§Modos) escribe archivos en el cerebro en vez de hablar.

## Qué hace por defecto

1. **Busca en el mercado que le indiquen** (`mercado`: `en` · `br` · `eu` · `es` · o un ISO-2). Sin argumento, el default histórico: mercados NO hispanos (PT, EN, IT, FR, DE). El hispano se barre **solo como mercado fuente** (ver §Mercado hispano).
2. Agrupa los resultados por anunciante y cuenta cuántos ads activos tiene cada uno.
3. Se queda con los **winners duros**: anunciantes con **~30+ ads que llevan 7+ días corriendo** sobre la misma oferta, contados **en el país cazado**. Los ads creados hoy no cuentan.
4. Los rankea por señales de escala y devuelve la shortlist con link a la landing (o la ficha reconstruida si cierra en WhatsApp), cantidad de ads, antigüedad y el ángulo que están usando.

## Requisito ⚠️

Usa la herramienta **`ads_library_search` del conector oficial de Meta** (el de Facebook — NO un MCP de terceros). Tenés que tenerlo **instalado** y con al menos una cuenta de ads activa en la sesión. Si está diferida, cargarla con ToolSearch.
- Es **solo lectura**: no toca tu cuenta ni crea nada → cero riesgo de baneo.
- **Fallback sin conector**: si no lo tenés instalado, hacé la caza a mano en `facebook.com/ads/library` (Chrome MCP o captura de pantalla) con los mismos filtros y la misma lectura de señales. Más lento, pero funciona. **En modo bandeja NO hay fallback**: sin conector o sin navegador, la sesión deja una línea en `log.md` y sale sin estimar nada.

También se usa el **navegador (Browser MCP o Chrome MCP)** para el Paso 3 · Filtro B: entrar al embudo de cada candidato y verificar que sea una VSL/TSL/checkout real. Sin navegador no se puede cerrar la verificación de embudo → avisar y no dar candidatos por válidos.

## Argumentos

| Argumento | Valores | Default |
|---|---|---|
| `nicho` | keyword / nodo de la cola (`veterinaria/grandes-animales-agro`) | obligatorio salvo modo `huella` |
| `mercado` | `en` (US GB) · `br` (BR, PT control) · `eu` (IT FR DE PT) · `es` (MX CO AR PE CL **BO EC GT** ES) · ISO-2 | no hispano (PT EN IT FR DE) |

> ⚠️ El bloque `es` **sin Bolivia/Ecuador/Guatemala subcuenta a los operadores andinos** (veterinaria, 2026-09-07: Amo la Zootecnia tenía 6 ads y la API devolvió 4). Y al abrir un `ad_snapshot_url` en el navegador, **esperar ~4 s** antes de leer: sin espera solo carga el encabezado.
| `modo` | `nicho` (clásico) · `huella` · `perforar` · `operadores` | `nicho` |
| `salida` | `chat` · `bandeja` | `chat` |

Los modos `huella` / `perforar` / `operadores` y la salida `bandeja` son los del programa de caza automatizado; su detalle está en `referencias/modos-y-bandeja.md` y el método en la página `automatizar-la-caza-de-winners` del cerebro. **Las reglas de evidencia de esta página valen igual en todos los modos.**

## Paso 1 — Barrido

⚠️ La tool **solo permite INCLUIR países, no excluirlos**. Por eso el mercado se elige con dos palancas: (a) keywords en el idioma del mercado y (b) la lista de países del `mercado`.

Llamar a `ads_library_search` con:
- `search_terms`: **una** keyword o frase por llamada (es el texto del creativo). Para probar N variaciones → N llamadas. **El matcher es AND por token: frases largas dan 0 por construcción; buscar con pares de palabras.**
- `countries`: la lista del `mercado` (correr por país o en tandas). Omitir `countries` SOLO si querés barrido global.
- `ad_active_status`: `ACTIVE` (default de caza). **`ALL` es obligatorio cuando un mercado da cero**: distingue un hueco de un cementerio (`el-hueco-que-es-cementerio`).
- `limit`: hasta 50. Si devuelve 50, hay más: la cohorte contada es un **piso** (`≥`).
- `advertiser_request`: el pedido del usuario con sus palabras.

Generar keywords por 4 ejes: **formato** (ebook, guia, template, kit, método, protocolo...), **disparadores de compra impulsiva**, **footprints técnicos** (dominios de Hotmart/Kiwify/Gumroad/Payhip como `search_terms`) y **keywords del nicho traducidas al idioma destino**. Para Brasil funcionan: método, segredo, desafio, renda extra, secar barriga, reconquista, passo a passo. Para inglés: method, secret, challenge, blueprint, protocol, hack.

**Reglas de barrido que salieron de las cazas (obligatorias):**
- **Un mercado no se declara vacío con menos de 4-5 keywords del vocabulario nativo** (matemáticas 🇮🇹, 2026-08-27: una keyword dijo «vacío», cinco encontraron un whale de 101 ads).
- **Buscar angosto para ver la cola larga.** En nichos de churn la keyword amplia devuelve 50 ads de las últimas 48 h y la cohorte queda invisible; la angosta trae las longevidades (matemáticas 🇧🇷, 2026-09-02).
- **El cero no descarta.** Un nicho se descarta solo después de (a) 4-5 keywords nativas, (b) un nivel de subnichos por avatar/materia/formato mirado y (c) `ALL`. Antes de eso el veredicto es «barrido superficial», no DESCARTAR.
- **Leer el idioma de cada creativo.** Keywords idénticas en varias lenguas (`farmacologia`, `peptide`, `dietoterapia`) inflan el mercado 3-8×; la moneda tampoco dice el país del operador.
- **Cruzar la lista de trampas de keyword** de `cazas/cola.md` del cerebro antes de generar keywords, y agregar las nuevas.

De cada ad la tool devuelve: texto del creativo, página, **fecha de creación** y `ad_snapshot_url` (vista visual del ad).

### Mercado hispano (`mercado: es`) — fuente, no destino

Excepción explícita de Franco (Colombia 2026-08-28; programa de caza 2026-09-07). El hispano está cada vez más competido y **una oferta que funciona ahí casi siempre se puede llevar a Europa**. Reglas propias:
- Se caza **para modelar y lanzar en otro mercado**: el veredicto de cada hallazgo es **a qué mercado con hueco se lleva** (`adaptar-winner-extranjero`), nunca «entrar a competir en el hispano».
- El cierre dominante es **WhatsApp / Messenger** → aplicar el Filtro B-WA de abajo, no descartar.
- Trampas propias: keywords compartidas con IT/PT, precios con moneda local que no dicen el país del operador, y fanpages que rotan.

## Paso 2 — Contar el arsenal de cada anunciante

Del barrido salen páginas candidatas. Para cada anunciante prometedor, llamar de nuevo a `ads_library_search` con `page_ids: ["<id de la página>"]` **Y `countries: ["<ISO-2>"]`** → devuelve los ads de esa página en ESE mercado. Con eso se cuenta el arsenal real y la longevidad de cada ad.

> ⛔ **`page_ids` SIN `countries` es un error, no un atajo.** Sin filtro de país la tool devuelve el arsenal **global** de la página, que puede ser 3-4× el del mercado que estás cazando — y el link de Ads Library que después entregás SÍ va filtrado por país, así que el número y el link describen cosas distintas. Caso real (caza Colombia, 28-ago-2026): *Hijos con Carácter* dio **42 ads sin filtro y 13 con `countries:["CO"]`**. **El conteo y el link se hacen sobre el mismo país, siempre.**

> 📌 **Anotar SIEMPRE dos datos por candidato: el `page_id` y el país donde está anunciando.** Los dos son obligatorios para armar el link de Ads Library que va en el output. Si un anunciante corre en más de un país, anotar el país principal y, si son relevantes, dar un link por país.

> 🧟 **La API puede quedarse ciega con una página entera** (Lobo de Cenizas, 2026-09-04: 0 resultados con y sin `countries`). Si el `page_id` da cero y el anuncio existe, medir por navegador con búsqueda de frase exacta. Y **el `page_id` de un reel no es el del anunciante**.

**El filtro madre (winner duro) — se mide sobre la COHORTE DE 7 DÍAS, no sobre el total:**

Para cada candidato, partir sus ads activos en dos grupos usando `ad_creation_time`:
- **Churn** — creados hace menos de 7 días. **No prueban nada**: son la tanda de hoy.
- **Cohorte 7+** — creados hace 7 días o más y **todavía activos**. Estos son los que sobrevivieron: nadie deja corriendo una semana lo que no vende.

**Pasa el filtro madre quien tiene ~30+ ads en la cohorte 7+, en el país cazado.** El total de activos es contexto, no evidencia.

> ⛔ **El error que este filtro existe para evitar** (caza Colombia, 28-ago-2026): se leyó el filtro como *"¿existe al menos un ad de 7+ días?"* en vez de *"¿cuántos ads llevan 7+ días?"*. Con esa lectura, una página que **recrea todo su arsenal cada mañana** pasa el filtro por un único sobreviviente.
>
> | Anunciante | Activos en 🇨🇴 | Cohorte 7+ | Veredicto real |
> |---|---|---|---|
> | Megapack de Lectoescritura | 64 | **≥40** (cohortes a 10·14·16·29·38·54·63·65 d) | winner |
> | Hijos con Carácter | 13 | **7** | tester |
> | Paquete de Diseños | ~104 | **0** (ninguno pasa las 72 h) | fábrica de churn |
>
> **Un anunciante con 100 ads activos y 0 en la cohorte 7+ no es un whale: es una página que quema creativos.**

**Cómo se reporta (obligatorio):** siempre `cohorte 7+ / total activos` juntos, nunca el total solo. Y si la cohorte es chica, decirlo aunque el total impresione.

> 🧟 **Ads zombis:** `ad_creation_time` mide cuándo se creó el ad, no que haya gastado. Dos anunciantes brasileños mostraban 155 y 106 días y no tenían una sola impresión. **Toda longevidad que vaya a un output se confirma abriendo el `ad_snapshot_url`.**

> 🏭 **Fábrica multi-SKU disfrazada de competidor:** una página con 54 ads puede tener uno del nicho y 53 de amigurumi. **Mirar el catálogo antes que el conteo.** El umbral es sobre **la misma oferta**.

## Paso 3 — Filtros anti–falso positivo (OBLIGATORIO antes de rankear) ⛔

Volumen + longevidad NO alcanzan. Antes de meter a cualquier candidato en la shortlist, tiene que pasar estos filtros. Si falla uno, se descarta (o se marca como "no modelable" y se explica por qué).

### Filtro A — ¿Es una marca personal consolidada? → DESCARTAR
Las marcas personales fuertes (un coach/gurú con nombre propio, cara, autoridad y audiencia ya construida) **rompen la lógica de la caza**. Su infoproducto de entrada de $12-19 es un **tripwire**: no lo corren porque ese front-end sea rentable por sí solo, sino para **capturar comprador y escalarlo por su escalera de valor** (mentoría, high-ticket, comunidad).
- Su volumen/longevidad valida **la marca y el back-end**, NO que el infoproducto de entrada sea rentable solo.
- **Nosotros no tenemos esa marca ni esa escalera** → no es modelable.
- **Señales a descartar**: misma cara/voz en todos los creativos, autoridad ("como te enseñé", seguidores, prensa), webinar/evento en vivo, "mi método", venta de mentoría/coaching visible en el funnel.
- **Lo que SÍ queremos**: páginas **fantasma / sin marca personal** que **viven o mueren por la economía del front-end**.

> ⚠️ **La marca personal se juzga en los ANUNCIOS, no en la landing** (Forgotten Home Apothecary, 2026-09-04). Un nombre de persona como página tampoco alcanza: *Ana Valentina Lima* era un fantasma de 35 seguidores cuyo nombre no aparecía ni en el copy ni en el checkout. Lo inmodelable es que **el creativo dependa de un rostro**.

### Filtro B — Verificar el embudo (obligatorio, comprar con los ojos) 🔎
**Nunca asumir el funnel por el anuncio.** Para cada candidato que pasó el volumen/longevidad, **abrir la página del anuncio en el navegador** y recorrer el embudo hasta el checkout.

**Procedimiento (rápido, ~1-2 min por candidato):**
1. Abrir el `ad_snapshot_url`. Ahí se ve el creativo y el **link de destino** (botón/CTA del anuncio).
2. **Mirar a dónde va el destino.** Si es `wa.me`, `api.whatsapp.com`, `m.me` o un botón «Enviar mensaje» → **saltar a B-WA** (abajo). Si es una URL normal → seguir.
3. **Seguir ese link** hasta la landing real y avanzar el funnel un paso más (scrollear, buscar el botón de compra, llegar al checkout).
4. Leer la página con `get_page_text` / `read_page` y **clasificar el tipo de embudo**: **VSL** · **TSL / advertorial→VSL** · **quiz/survey → oferta** · **directo a checkout / página de producto con precio**.
5. Confirmar que la página **está diseñada para vender un infoproducto**: checkout visible directo, o VSL/TSL con oferta diferida (el botón suele aparecer al minuto 10-15: **no descartar por «no veo botón»**).

**Qué es PASA vs FALSO POSITIVO:**
- ✅ **PASA**: el clic termina en una VSL/TSL/quiz/checkout **diseñada para vender un infoproducto**, o en un embudo WA que pasa el test del copy.
- ⛔ **FALSO POSITIVO típico**: página de puro texto que NO empuja a ninguna oferta; link roto; redirect a home genérica; "solo junta leads/seguidores" sin producto prometido; curso presencial; servicio; producto físico donde el objeto es el mecanismo.
- Anotar en el output: **tipo de embudo verificado** (VSL / TSL / quiz / directo / **WA**), qué infoproducto vende y a qué precio. Si no se pudo verificar (link caído, login, geobloqueo), decirlo explícito — no darlo por válido.

> 📦 **Ser producto físico NO descarta por sí solo** (Franco, 2026-09-04): si el dolor se resuelve con conocimiento y el objeto no es el mecanismo, se guarda como molde a convertir (`modelar-producto-fisico-como-infoproducto`). Lo que descarta es que el formato digital equivalente esté saturado o que el saber se regale como bonus del físico.

### Filtro B-WA — Embudo WhatsApp / Messenger: oferta reconstruida desde el copy (Franco, 2026-09-07)

**«Cierra en WhatsApp» dejó de ser motivo de descarte.** En LATAM es el embudo normal del infoproducto low-ticket, y se modela igual: la oferta se reconstruye desde el copy y se relanza **con landing y a precio mayor**. Válido en **todos los mercados**.

- **La evidencia es la misma** (cohorte 7+, escalonamiento, duplicación, Filtro A). Lo que cambia es cómo se verifica: no hay embudo que recorrer, así que se lee **el copy del anuncio + el mensaje prellenado del botón**. En este formato **el anuncio ES la página de ventas** — es el swipe más completo que da la Library.
- **Test del copy (WhatsApp cierra de todo — presenciales, servicios, suplementos, academias):** ¿prueba que es un infoproducto **entregable digitalmente**?
  - ✅ Pasa: PDF, e-book, guía, plantillas, «te llega al instante», «acceso inmediato», precio escrito, sin ciudad ni sede.
  - ⛔ Cae: «inscripciones abiertas», cupos, sede, «agendá tu consulta», envío físico, o un copy que solo dice «escribime para más info» sin decir qué vende. **Sin oferta en el copy no hay oferta que reconstruir, por más ads que tenga.**
- **Filtro C: NO EVALUABLE.** Los bumps y upsells recién se ven hablando con el bot o el vendedor. Se anota «escalera n/e» (ni pasa ni falla) y la ficha lo dice explícito: **el back-end lo diseña Franco desde cero**.
- **Ficha de salida distinta:** qué vende · promesa · dolor · precio dicho (**piso, no referencia**: la landing cobra más) · bonos nombrados · **lista explícita de lo que no se sabe**.
- **Agrupar operadores por número de teléfono del botón o por el texto del mensaje prellenado**: rotan muchas fanpages y no hay dominio que los una. Evita contar cinco veces al mismo vendedor.
- ⛔ **Nunca escribirle al vendedor**, ni en manual ni en automático. Es una acción hacia afuera y contamina su embudo. Si hace falta el precio real o el contenido, lo pide Franco desde su teléfono.
- **Veredicto típico:** no «entrar» sino **arbitraje de embudo + arbitraje de mercado** (misma oferta con landing, precio mayor, otro país) → estrategia `modelar-embudo-whatsapp-a-landing`.

### Filtro C — ¿El front-end es el producto, o es carnada de un back-end?
Aunque tenga BCL y venda algo, preguntarse **de dónde sale la plata**. Si el front-end barato es claramente la puerta a una escalera cara (upsells agresivos a mentoría/coaching, marca detrás), el front-end **no está validado como producto rentable por sí solo**. Modelable = el infoproducto de entrada se sostiene solo. **En embudos WA este filtro se marca n/e** (ver B-WA).

> Regla de oro: **modelamos productos, no marcas.** Un winner válido es una oferta de front-end que un desconocido sin audiencia podría relanzar y que se banca sola.

## Señales de winner — escalera de certeza

> Todos los niveles se cuentan sobre la **cohorte 7+** (ads con 7 o más días corriendo, en el país cazado), nunca sobre el total de activos.

- **Nivel 1 — convierte**: 8+ ads en la cohorte, con antigüedad de 7-20 días. ⚠️ **Para dar una tarjeta en modo bandeja el piso es 10, y de un solo `page_id`** (Franco, 2026-09-23): no se suman fanpages hermanas ni se compensa el volumen con la longevidad de un ad suelto.
- **Nivel 2 — escalando**: ~30 ads en la cohorte.
- **Nivel 3 — WHALE (la casi-segura)**: **50-100+ ads en la cohorte** sobre una misma oferta, y/o los mismos ads corriendo **45-90+ días** sin pausa. La señal más fuerte es el **escalonamiento**: cohortes sucesivas a 10, 20, 40, 60 días prueban que el anunciante fue dejando vivo lo que ganaba, tanda tras tanda. Al detectar un whale, enumerar todo su arsenal con `page_ids`, mapear landings, precios y ángulos.
- **Duplicación de creativos**: el mismo creativo repetido 10-20 veces = ese ya ganó el test interno del anunciante. Anotar esos `ad_snapshot_url` aparte — son los ángulos a modelar primero.
- Todos los creativos apuntando a la MISMA landing (o al mismo número de WhatsApp).
- Misma oferta corriendo en 5-10 fanpages distintas = se esconde de los cloners → convierte seguro.
- Descartar marcas personales consolidadas (Filtro A), todo lo que no pase la verificación de embudo (Filtro B / B-WA) y fanpages "front" duplicadas que no gastan.

## Veredicto de competencia

Contar cuántos anunciantes distintos atacan la misma promesa:
- **ENTRAR**: 2-6 anunciantes activos con gasto sostenido y ninguno domina → demanda validada y espacio.
- **SUBNICHO**: 7+ anunciantes con creativos muy parecidos → validado pero saturado. Proponer 3 subnichos concretos (mismo dolor, avatar más específico).
- **DESCARTAR**: 0-1 anunciantes o ads que mueren a los pocos días → demanda no validada. **Solo se declara con las tres condiciones de «el cero no descarta»; si no, es «barrido superficial» y el nicho vuelve a la cola con subnichos.**
- **WHALE DOMINANTE**: un jugador domina con señales de Nivel 3 → no competirle de frente en su mercado. Modelar su oferta y lanzarla traducida en otro mercado con hueco.

## Arbitraje multi-mercado

Si encontrás un winner fuerte, chequeá si el mismo ángulo está libre en otro mercado. Repetir la búsqueda con `countries: ["<ISO-2>"]` traduciendo el término:
- 🇧🇷 Brasil y 🌎 hispano — cunas de las olas low-ticket → mercados FUENTE
- 🇺🇸 🇬🇧 inglés · 🇮🇹 🇫🇷 🇩🇪 🇵🇹 Europa · 🇷🇴 🇨🇿 🇵🇱 el Este (donde la casa ya opera)

**Orden de prioridad de destino:** 1) inglés (US/GB), 2) Europa (IT/FR/DE), 3) Brasil/Portugal y el Este. Se **modela** desde el mercado fuente (saturado, funnels maduros) y se **lanza** en un destino con 0-3 players débiles. Si en el destino ya aparecen testers con ads de pocos días, la ventana se está cerrando. **Un destino vacío se confirma con `ALL`**: puede ser hueco o cementerio.

## Output (salida `chat`)

Devolver en el chat la **shortlist rankeada de 3-5 anunciantes** que pasaron TODOS los filtros, cada uno con:
- **Nombre de la página + link a su perfil de Ads Library filtrado por el país donde anuncia** (obligatorio, ver abajo) + link a la landing (o la ficha reconstruida si es WA)
- **`cohorte 7+ / total activos`** en ese país, y el escalonamiento (ej: "≥40 / 64 — cohortes a 10·16·29·54·65 d"). **Nunca el total solo.** Este par tiene que poder reproducirse abriendo el link que entregás.
- **Tipo de página**: fantasma/sin marca (✅ modelable) vs marca personal (⛔ descartar)
- **Embudo verificado**: VSL / TSL / quiz / directo / **WA (reconstruido, escalera n/e)** + qué infoproducto vende y a qué precio.
- Hook/ángulo principal (el dolor que atacan = lo validado)
- Los `ad_snapshot_url` de los creativos más duplicados

### 🔗 Link de Ads Library por anunciante — OBLIGATORIO

**Nunca presentar un anunciante sin el link a su perfil de Ads Library, y ese link SIEMPRE va filtrado por el país específico donde está anunciando.**

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&view_all_page_id=<PAGE_ID>&search_type=page&media_type=all
```

- **Un link por anunciante, mínimo.** Si corre la misma oferta en varias fanpages, dar el link de **cada fanpage**, todas filtradas por país.
- Si corre en varios países, un link por país relevante.
- `active_status=active` por defecto; `all` solo investigando historial.
- Este link muestra **todo el arsenal de la página**; el `ad_snapshot_url` muestra **un creativo**. Se entregan los dos.

⚠️ **Antes de presentar la shortlist, correr Paso 3 sobre cada candidato.** Es preferible una shortlist de 1-2 winners reales que 5 falsos positivos.

Cerrar con el veredicto (ENTRAR / SUBNICHO / DESCARTAR / WHALE) y el par mercado fuente→destino. Si el usuario quiere, guardar todo en un `.md`.

**GATE previo (Paso 3) — eliminatorio, no puntúa:** para entrar al scoring, el candidato debe (a) NO ser marca personal consolidada y (b) tener embudo verificado que vende un infoproducto modelable (o embudo WA que pasa el test del copy). Si falla el gate, queda afuera **por más score que sacaría**.

**Score de 4 señales** (solo para los que pasan el gate; 1 punto c/u): ① longevidad — la cohorte llega a 45+ días; ② volumen — 50+ ads **en la cohorte 7+** de un solo jugador sobre la misma oferta, en el país cazado; ③ duplicación — mismo creativo repetido 10+ veces **dentro de la cohorte**; ④ hueco de arbitraje — sin equivalente fuerte en un mercado destino prioritario. **4/4 = candidata A**; 3 = candidata B; ≤2 = observar. En WA se agrega «escalera n/e» al lado del score.

Recordatorio: el whale valida la **OFERTA**, no te salva de un test sucio. Landing degradada, pixel ciego o un solo conjunto queman igual — cuando lances, armá el test en serio.

## Salida `bandeja` (programa automatizado) — resumen

La sesión **no habla**: escribe. Detalle completo en `referencias/modos-y-bandeja.md`.
1. Antes de empezar lee `cazas/cola.md`, `cazas/descartados.md` y `cazas/bandeja.md` del cerebro.
2. Informe completo en `RAW/cazas-auto/YYYY-MM-DD-<sesión>-<modo>-<nodo>.md` (con la sección **Cobertura**).
3. Una fila por candidato que pasó el gate en `cazas/bandeja.md`, etiquetada `sin-revisar`. **Nunca** con veredicto DESCARTAR: eso lo dice Franco.
4. Actualiza el nodo en la cola (estado, cobertura, bitácora) y agrega trampas nuevas.
5. Una línea en `log.md`.
6. **Nunca**: crea páginas de producto, escribe 🔴 en `descartados.md`, toca `index.md`, ni contacta vendedores.
`````

## Apéndice A2 — `%USERPROFILE%\.claude\skills\cazar\referencias\modos-y-bandeja.md`

`````markdown
# Modos del programa de caza y salida a bandeja

Referencia operativa de `/cazar` para las corridas del programa automatizado (método en la página
`automatizar-la-caza-de-winners` del cerebro: la carpeta de trabajo donde viven `cazas/` y `RAW/`).
Las reglas de evidencia (cohorte 7+, Filtros A/B/B-WA/C, links por país) son las de `SKILL.md` y
**no cambian por el modo**.

## 0. Arranque de una sesión automática

1. Leer `CLAUDE.md` del cerebro (§7.4), `cazas/cola.md`, `cazas/descartados.md`, `cazas/bandeja.md`.
2. Comprobar `ads_library_search` (cargar con ToolSearch si está diferida) y el navegador. **Si falta
   uno, escribir en `log.md`** `## [fecha] caza-auto | <sesión> — sin conector/navegador, no corrió`
   **y salir.** No se estima nada.
3. Determinar **sesión** (`en` / `br` / `es`) y **modo** por la tabla de rotación de la cola (o el
   argumento explícito).
4. Elegir el **nodo** por el orden de la cola: `virgen` más viejo → `superficial` más viejo → `🟡`
   vencido; primero los que tienen el mercado de la sesión; nunca uno tocado por otra sesión en los
   últimos 7 días (mirar la bitácora de la cola).
5. Escribir la línea en la **bitácora de la cola ANTES de cazar** (así otra sesión no lo agarra).

## 1. Modo `huella` (A) — descubrir por formato

No parte de un nicho: parte de la **huella del formato** y deja que el nicho emerja.

- Keywords de arranque por sesión (pares de palabras, el matcher es AND por token):
  - **br:** `hotmart`, `kiwify`, `pay hotmart`, `acesso imediato`, `e-book`, `passo a passo`, `R$ 19,90`, `R$ 27`, `R$ 37`, `R$ 47`, `R$ 97`, `método`, `segredo`, `desafio`.
  - **en:** `gumroad`, `payhip`, `etsy digital`, `instant download`, `printable`, `digital download`, `$7`, `$17`, `$27`, `$37`, `blueprint`, `protocol`, `cheat sheet`.
  - **es:** `hotmart`, `acceso inmediato`, `PDF`, `guía`, `plantillas`, `te lo envío`, `por WhatsApp`, `S/`, `COP`, `MXN`, `$9`, `$17`, `método`, `paso a paso`.
- Correr 8-12 huellas × los países de la sesión. Agrupar por anunciante; para los que asoman, contar
  el arsenal con `page_ids` + `countries`.
- **Clasificar cada anunciante que pasa el filtro madre en un nicho.** Si el nicho no existe en la
  cola, agregarlo como nodo `virgen` (o `superficial` si ya se midió algo) con la nota «apareció por
  huella el <fecha>».
- Anotar en la cola qué huellas rindieron y cuáles trajeron basura (short-dramas, ecommerce).

## 2. Modo `perforar` (B) — bajar un nicho un nivel

Toma un nodo `superficial` (o `virgen` con hijos ya propuestos) y lo abre:

1. Generar **4-6 subnichos concretos** por tres ejes: **avatar** (estudiante / profesional / padre /
   dueño), **materia o problema** (la parte del nicho que duele), **formato** (plantillas, examen,
   protocolo, calculadora, tarjetas). Si la cola ya lista hijos, usar esos.
2. Por subnicho, **4-5 keywords nativas y angostas** en el idioma de la sesión. Cruzar las trampas
   de la cola antes.
3. Correr; ante un cero, **repetir con `ad_active_status: ALL`** y anotar si es hueco o cementerio.
4. Cada subnicho queda en la cola como hijo con su estado; el padre pasa a `profundo`.
5. Veredicto por subnicho, nunca por el padre entero.

## 3. Modo `operadores` (C) — seguir fábricas y agenda

1. Tomar la tabla «Operadores a seguir» de la cola y la «Agenda de re-caza» del hub `cazas/cazas.md`
   con fecha vencida o dentro de la semana.
2. Por operador: `page_ids` + `countries` por cada país donde corre; comparar contra lo anotado en su
   página del cerebro: **¿SKU nuevo? ¿país nuevo? ¿cohorte creció o se apagó?**
3. Un SKU nuevo que pasa el gate va a la bandeja como candidato; un país nuevo se anota como
   «señal de cierre de ventana» en la página del nicho **y** en la bandeja (fila de tipo `señal`).
4. Un 🟡 vencido que sigue igual se re-fecha (+4 semanas) en el hub; si cambió, va a la bandeja.

## 4. El informe: `RAW/cazas-auto/YYYY-MM-DD-<sesión>-<modo>-<nodo>.md`

```
# Caza automática — <sesión> · <modo> · <nodo> — <fecha>

## Shortlist
(formato de SKILL.md: por candidato nombre + link Ads Library por país + cohorte/total +
escalonamiento + tipo de página + embudo verificado (o ficha WA) + hook + snapshots duplicados + score)

## Veredicto provisorio
ENTRAR → <destino> / SUBNICHO / WHALE / observar. Nunca DESCARTAR.
Par fuente → destino y por qué (con ALL si el destino dio cero).

## Cobertura
| Keyword | País | ACTIVE | ALL | Qué trajo |
...
Trampas nuevas: ...
Nodos nuevos propuestos para la cola: ...

## Lo que no se pudo verificar
(links caídos, geobloqueo, API ciega, WA sin precio en el copy)
```

**Ficha WA** (reemplaza «landing + precio» cuando el embudo es WhatsApp/Messenger):
`vende:` · `promesa:` · `dolor:` · `precio dicho (piso):` · `bonos nombrados:` · `teléfono/mensaje prellenado (para agrupar):` · `no se sabe:` (contenido exacto, escalera, garantía…) · `escalera: n/e`.

## 5. La tarjeta en `cazas/bandeja.md` (lo único que Franco ve)

**Máximo dos tarjetas por sesión y por día.** Regla de Franco (2026-09-07): «uno o dos infoproductos
ganadores por día y por mercado, por qué es ganador, qué se puede hacer con él, el link de su biblioteca
de anuncios. Nada de informes largos.» El informe de §4 es evidencia; **no se le muestra**.

**Vara para tener tarjeta (Franco, 2026-09-23):** pasa el gate **y** tiene, **UN SOLO anunciante, al
menos 10 ads con 7+ días corriendo** en el país cazado. Si nadie llega, **una sola línea** («ES 09-08:
nada que pase la vara; se barrió X, Y, Z»). Nunca rellenar.

> ⛔ **Los 10 se cuentan por `page_id`.** No se suma la cohorte de varias fanpages que corren el mismo
> molde, y **la longevidad sola no reemplaza el volumen**. El 22-09 la sesión ES dio tarjeta a una red
> mexicana de cinco fanpages sumando 26 en cohorte (ninguna pasaba de 6) y apoyándose en un ad de 161
> días; **al día siguiente esa fanpage había apagado sus 13 ads de golpe**, el de 161 días incluido.
> Un ad viejo rodeado de cinco hermanos no es un ganador: es un ad que nadie apagó.

**Una tarjeta = un producto/oferta**, no un anunciante: si dos operadores corren la misma oferta, van
juntos en la tarjeta (eso es justamente la prueba). Formato, diez líneas:

```
### 🎯 <Producto> — <anunciante(s)> <país> · `nodo` · <fecha> · sesión <EN/BR/ES>
- **Qué es:** qué vende, formato, precio (piso si es WA).
- **Por qué es ganador:** cohorte 7+/activos · longevidad · fantasma · embudo verificado · cuántos operadores.
- **Qué hacer:** modelar tal cual / si es FÍSICO: cómo pasarlo a digital / si es APP: cómo pasarlo a PDF o a app propia / si es WA: arbitraje de embudo (landing a 3-4× el precio) · destino sugerido · ángulo.
- **Ads Library:** link filtrado por país (uno por anunciante).
- **Landing:** link (o «WA: ficha reconstruida» + lo que no se sabe).
- Score n/4 (· escalera n/e) · Decisión: —
```

Debajo de las tarjetas, **«Señales del día»** en una línea por ítem: lanzamientos sin cohorte, re-mediciones
con fecha, cementerios. Sin tarjeta.

- Si el candidato ya está en `descartados.md`, **no va a la bandeja**: se menciona en el informe.
- Si ya tiene página de producto en el cerebro, va como señal (qué cambió), no como tarjeta nueva.
- La sesión escribe la tarjeta **también en su mensaje final del chat**, tal cual, para que Franco la
  lea sin abrir nada.

## 6. Cierre de la sesión

1. Actualizar el nodo en `cazas/cola.md`: estado nuevo, cobertura (conteo de keywords y fecha), hijos
   nuevos, trampas nuevas, y completar la línea de la bitácora.
2. `log.md`: `## [YYYY-MM-DD] caza-auto | <sesión> <modo> <nodo> → <n> candidatos a bandeja`.
3. **No** tocar `index.md`, **no** crear páginas en `wiki/productos/`, **no** escribir 🔴 en
   `descartados.md`, **no** contactar vendedores.

> Para escribir en el cerebro: nunca `open(p,'w')` sobre un archivo existente; para agregar al log se
> abre en modo `a` (los CRLF del archivo entero se pierden si se reescribe); si es Python, script en
> archivo y `PYTHONIOENCODING=utf-8`.
`````

## Apéndice B1 — `<carpeta de trabajo>\cazas\cazas.md`

`````markdown
# Cazas — el hub

Vista única de todo lo cazado. Método: [[automatizar-la-caza-de-winners]] · trabajo pendiente: [[cola]] ·
tarjetas sin revisar: [[bandeja]] · lista negra: [[descartados]].

## Winners cazados

Los que {{DUENO}} aprobó como `Idea` en una revisión de la bandeja.

| Fecha | Producto | Anunciante | Mercado fuente → destino | Ficha |
|---|---|---|---|---|
| | | | | |

## Agenda de re-caza

Lo marcado `re-cazar <fecha>` o 🟡 con fecha. Las sesiones en modo C lo miran cuando la fecha vence o cae
dentro de la semana.

| Fecha | Qué | Mercado | Por qué se re-mira |
|---|---|---|---|
| | | | |

## Territorios descartados

Ejes × mercado que no dan infoproducto modelable (con 4-5 keywords nativas, subnichos y `ALL` mirados).

| Eje | Mercado | Fecha | Motivo |
|---|---|---|---|
| | | | |
`````

## Apéndice B2 — `<carpeta de trabajo>\cazas\cola.md`

`````markdown
# Cola de caza — el árbol de nichos

Fuente de trabajo del programa de caza automatizado ([[automatizar-la-caza-de-winners]]). Cada sesión
({{SESIONES}}) elige de acá **qué** cazar y en **qué modo**, y al terminar actualiza su nodo.

> ⛔ **Regla madre: el cero no descarta.** Un nodo pasa a `descartado-eje` solo después de (a) 4-5
> keywords nativas, (b) un nivel de subnichos perforado (modo B) y (c) `ad_active_status: ALL` mirado.
> Antes de eso vuelve como `superficial`. Los 🔴 los pone **{{DUENO}}**, nunca una sesión automática.

## Estados

| Estado | Significa | Qué hace la sesión con él |
|---|---|---|
| `virgen` | nunca se barrió | **prioridad 1** — modo A o B |
| `superficial` | se barrió con pocas keywords o un solo mercado | **prioridad 2** — modo B (perforar) |
| `profundo` | 4+ keywords nativas por mercado, subnichos mirados | solo modo C (operadores/agenda) |
| `ENTRAR` | hay molde y destino; el producto está en el catálogo o en camino | modo C: vigilar la ventana |
| `propio` | producto nuestro vivo en el nicho | modo C: vigilar competidores |
| `descartado-eje` | ese eje, en esos mercados, no da infoproducto modelable | no se toca; los hermanos sí |
| `🔴` | descarte permanente del dueño | no se toca |
| `🟡 <fecha>` | revisable en fecha | modo C cuando llega la fecha |

**Orden de elección:** `virgen` más viejo → `superficial` más viejo → `🟡` vencido. Dentro del mismo
estado, primero el nodo cuyo mercado coincide con la sesión. Una sesión no repite un nodo que otra
sesión tocó en los últimos 7 días.

---

## El árbol

Cargá acá tus nichos. Un nodo por nicho o subnicho (`nicho/subnicho`). Las keywords literales viven en
la página del nicho de tu wiki; acá va el conteo y la fecha. La columna Mercados dice a qué sesión
le toca ({{SESIONES}}). Si el árbol está vacío, las sesiones arrancan en modo A (huella) y lo van llenando con
los nichos que emergen.

| Nodo | Padre | Mercados | Estado | Cobertura | Próxima acción |
|---|---|---|---|---|---|
{{NODOS}}

---

## Trampas de keyword (no se repiten)

Cada sesión la lee antes de generar keywords y **agrega** las que descubre.

| Keyword / patrón | Por qué falla | Qué usar |
|---|---|---|
| `book` `novel` `read` (EN) | short-dramas (cientos de miles de resultados) | entregable + tema |
| `Google Sheets` / `sheets` | short-dramas | pares: `spreadsheet template`, `planilha controle` |
| keywords idénticas en ES/IT/PT (`farmacologia`, `peptide`, `dietoterapia`) | el mercado parece 3-8× más grande | la palabra que **no** se comparte; leer el idioma de cada creativo |
| siglas cortas (`EKG`) | spam de webnovelas | frase de 3+ palabras |
| préstamos del inglés (`barista`, `latte art`, `Meal Prep`) | traen anunciantes de otros países | la palabra nativa |
| keywords amplias en nichos de churn | solo devuelven las últimas 48 h | **angosto para ver la cola** |
| frases largas en `search_terms` | el matcher es **AND por token** | pares de palabras |
| huellas anchas en 🇧🇷 (`acesso imediato`, `apostila`, `kiwify`, precios) | decenas de miles de ads, los 50 primeros son de hoy: sirven para leer nombres de página, no para medir | barrer → anotar ~30 páginas → contar cada una con `page_ids` + `countries`; rinden `guia prático pdf`, `planilha pronta`, `ebook completo`, `material digital` |
| bloque `es` sin BO / EC / GT | subcuenta a los operadores andinos | `countries: ["MX","CO","AR","PE","CL","BO","EC","GT","ES"]` |
| `ad_creation_time` viejo sin impresiones | ads zombis | abrir el snapshot: «isn't in the Ad Library / no impressions» no cuenta |
| follow ads («Visit Instagram profile») | infl an la longevidad | la longevidad se lee **sobre el ad que vende** |
| `limit: 50` que devuelve 50 ads de hoy | cohorte truncada | reportar como piso, repetir con `page_ids` + `countries` |
| snapshot sin espera | `get_page_text` devuelve solo el encabezado | `wait` 4 s antes de leer |
| landing de operador 🇧🇷 | geo-redirige por idioma | el precio del mercado cazado se mira desde el checkout |
| página que devuelve **0 con `ALL`** | no está pausada: ya no existe | anotarla como desaparecida |
| un whale migra de página sin apagar el negocio | contar solo la página madre lo da por muerto | contar también las páginas hermanas de su ficha |

## Operadores a seguir (modo C)

Fábricas multi-SKU y whales que muestran el próximo producto antes de que aparezca por keyword. Se
enumeran con `page_ids` + `countries`, siempre con el país. Cadencia: quincenal salvo que diga otra cosa.

| Operador | page_id | País | Por qué se lo sigue |
|---|---|---|---|
| | | | |

## Rotación vigente

{{ROTACION}}

## Bitácora de la cola

Una línea por sesión, la más nueva arriba. La sesión la escribe **antes** de cazar (con «en curso») y
la completa al terminar.

| Fecha | Sesión | Modo | Nodo | Keywords corridas | Resultado | Nodo queda en |
|---|---|---|---|---|---|---|
| | | | | | | |
`````

## Apéndice B3 — `<carpeta de trabajo>\cazas\bandeja.md`

`````markdown
# Bandeja — los ganadores del día, en tarjetas

Salida del programa de caza ([[automatizar-la-caza-de-winners]]). **Cada sesión deja acá como máximo
{{MAX_TARJETAS}} tarjetas por día**, una por producto ganador. Diez líneas cada una, nada más. La evidencia
completa (keywords, conteos, descartes) queda en `RAW/cazas-auto/` y **no se le muestra a {{DUENO}}**
salvo que la pida.

> **Regla:** «pocos infoproductos ganadores por día y por mercado, por qué es ganador, qué se puede hacer
> con él, y el link de su biblioteca de anuncios. Nada de informes largos.» Si un día no sale ninguno que
> cumpla la vara, se escribe **una línea** («XX <fecha>: nada que pase la vara; se barrió X, Y, Z») —
> **nunca se rellena el podio**.

**Vara para tener tarjeta:** pasa el gate (no marca personal + embudo verificado o WhatsApp con la oferta
en el copy) **y** además {{VARA}}. No se suman fanpages hermanas ni se compensa el volumen con la
longevidad de un ad suelto. Lo que pasa el gate pero no llega a la vara va como una línea de *señal*, no
como tarjeta.

**Cómo se revisa:** Claude muestra las tarjetas en el chat y **{{DUENO}} decide con palabras** — `Idea`
(se crea la ficha del producto) · `tirar` (a `descartados.md` con su motivo) · `re-cazar <fecha>` ·
`profundizar` (vuelve a [[cola]]). Nadie edita este archivo a mano. Las tarjetas decididas bajan al
histórico.

---

## Pendientes de revisión

{{MARCADORES}}

---

## Revisiones

| Fecha | Tarjetas revisadas | `Idea` | `tirar` | `re-cazar` | `profundizar` | Tasa |
|---|---|---|---|---|---|---|
| | | | | | | |

> Tasa = `Idea` / revisadas. Por debajo de 20 % se sube la vara; por encima de 70 % se baja.

## Histórico (decididas)

| Fecha | Sesión | Producto | Decisión | A dónde fue |
|---|---|---|---|---|
| | | | | |
`````

## Apéndice B4 — `<carpeta de trabajo>\cazas\descartados.md`

`````markdown
# Descartados — la lista negra de la caza

Anunciantes y ofertas que {{DUENO}} ya descartó. **Cada sesión la cruza antes de armar tarjetas**: lo que
está acá no vuelve como tarjeta (a lo sumo como señal de una línea, si cambió algo importante).

- 🔴 **permanente** — marca personal, no vende, ya testeado, no me interesa el rubro. Solo lo escribe
  {{DUENO}} (por boca de Claude en una revisión), nunca una sesión automática.
- 🟡 **revisable** — saturado ahora, no es el momento. Lleva fecha de re-caza.

El descarte se anota **por eje × mercado**, no por nicho entero: que un subnicho no dé en un país no
cierra el nicho.

| Anunciante / oferta | page_id | Nicho | Mercado | Motivo | Permanencia | Fecha |
|---|---|---|---|---|---|---|
{{EXCLUSIONES_FILAS}}
`````

## Apéndice B5 — `<carpeta de trabajo>\RAW\cazas-auto\README.md`

`````markdown
# RAW/cazas-auto — informes completos de las cazas automáticas

Un archivo por sesión: `YYYY-MM-DD-<sesión>-<modo>-<nodo>.md` (ej. `2026-09-08-es-A-huella.md`,
`2026-09-09-br-B-veterinaria-grandes-animales.md`).

Mismo formato de salida de `/cazar` (shortlist con `cohorte 7+ / activos`, links de Ads Library
filtrados por país, snapshots más duplicados, veredicto provisorio, par fuente→destino), más una
sección obligatoria **«Cobertura»**: keywords corridas por mercado, resultados por keyword, si se miró
`ALL`, y qué trampas nuevas aparecieron. Es lo que permite que la sesión siguiente no repita.

Las filas resumen van a `cazas/bandeja.md`; el nodo se actualiza en `cazas/cola.md`. Este archivo es
la evidencia. Cuando el dueño decide `Idea`, la página de producto se escribe desde acá (§7.4).

Como todo RAW: Claude lo lee, no lo reescribe.
`````

## Apéndice B6 — `<carpeta de trabajo>\wiki\estrategias\automatizar-la-caza-de-winners.md`

`````markdown
---
nombre: "Automatizar la caza de winners (programa de caza)"
tipo: estrategia
estado: en implementación — pasos 1-3 hechos el 2026-09-07 (cola + bandeja + skill v2 + CLAUDE.md §7.4 bis); faltan la corrida manual de cada modo y las tareas programadas
fecha: 2026-09-07
tags: [caza, automatizacion, especificacion]
---

# Automatizar la caza de winners — el programa de caza

**Problema que resuelve.** Franco necesita un catálogo amplio de productos validados para modelar cuando
uno de los actuales se muere, y no tiene tiempo de cazar a mano. La skill `/cazar` corrida a mano tiene
además un punto ciego documentado en [[cazas]]: parte de un **nicho que alguien tiene que nombrar**, y
si el nombre está mal nadie lo vuelve a nombrar. Un mercado se declaró vacío con una keyword
(matemáticas 🇮🇹, 2026-08), las keywords amplias solo devuelven el día de hoy, un cero no distingue
hueco de cementerio ([[el-hueco-que-es-cementerio]]), y los descartes se anotan por nicho cuando la
evidencia es por eje y mercado (veterinaria, artesanía, fisioterapia-b2b).

**Decisión de diseño (Franco, 2026-09-07).** No son «tres cazas programadas con una keyword del día».
Es **un programa de caza**: tres sesiones diarias repartidas por mercado que toman su trabajo de una
**cola** que vive en el cerebro, rotan entre **tres modos de descubrimiento**, y dejan todo en una
**bandeja de revisión** que Franco mira una vez por semana. El cerebro no se ensucia solo: ninguna
sesión automática crea páginas de producto ni descarta nada de forma permanente.

---

## 1. Los tres mercados

| Sesión | Mercados que barre | Rol del mercado |
|---|---|---|
| **EN** | 🇺🇸 US · 🇬🇧 GB (+ 🇦🇺 🇨🇦 si el arsenal lo pide) | Fuente y destino |
| **BR** | 🇧🇷 BR (+ 🇵🇹 PT como control) | Fuente (cuna de las olas low-ticket) |
| **ES** | 🇲🇽 🇨🇴 🇦🇷 🇵🇪 🇨🇱 🇪🇸 | **Fuente**. El veredicto de cada hallazgo es *a qué mercado europeo con hueco se lleva* ([[adaptar-winner-extranjero]]) |

La sesión ES es una **excepción explícita** a la regla de «mercados no hispanos» de la skill, con la
misma lógica que la caza de Colombia del 2026-08-28: el hispano está cada vez más competido, y una
oferta que funciona ahí casi siempre se puede llevar a Europa. Lo que NO se hace es entrar a competir
en el hispano.

## 2. Los tres modos (rotan por día)

| Modo | Qué hace | Qué entra a la cola |
|---|---|---|
| **A · Descubrir por huella** | Barre la **huella del formato**, no un nicho: dominios de plataforma y frases de entrega/precio (ver §2.1). Agrupa por anunciante, aplica cohorte 7+ y el gate. | Los **nichos que emergen** de los datos, como nodos nuevos. Acá aparece «plantillas para veterinarios» sin que nadie lo pida. |
| **B · Perforar un nicho** | Toma el nodo más viejo en estado *superficial* y lo baja un nivel: 4-6 subnichos concretos por **avatar, materia o formato** (estudiantes · pequeños animales · grandes animales · plantillas · examen), 4-5 keywords **nativas y angostas** por subnicho, `ALL` cuando da cero. | Los subnichos como hijos del nodo; el nodo pasa a *profundo*. |
| **C · Seguir operadores + agenda** | Enumera con `page_ids` + `countries` las fábricas multi-SKU ya cazadas (Fluidità, Farmácia Mapeada, Tales, ABA Tools, Emma Neumann, Digital Ninja Black…) para ver **qué producto nuevo están probando** antes de que aparezca por keyword; y ejecuta la **agenda de re-caza** de [[cazas]] que hoy nadie corre. | SKUs nuevos de operadores conocidos; nichos 🟡 que reabren. |

**Rotación semanal por defecto** (ajustable en la cola):

| Día | EN | BR | ES |
|---|---|---|---|
| Lun | A huella | B perforar | C operadores |
| Mar | B perforar | C operadores | A huella |
| Mié | C operadores | A huella | B perforar |
| Jue | A huella | B perforar | C operadores |
| Vie | B perforar | C operadores | A huella |
| Sáb | C agenda | A huella | B perforar |
| Dom | — (lint de la cola, una sola sesión) | | |

### 2.1. Huellas por mercado (modo A)

El matcher de `ads_library_search` es **AND por token**: se buscan **pares** de palabras, nunca
frases largas (caza café, 2026-09-01). Las huellas son puntos de partida, y cada sesión anota en la
cola cuáles rindieron.

- **BR:** `hotmart`, `kiwify`, `pay.hotmart`, `acesso imediato`, `e-book`, `passo a passo`, `R$ 19,90`, `R$ 27`, `R$ 37`, `R$ 47`, `R$ 97`, `método`, `segredo`, `desafio`.
- **EN:** `gumroad`, `payhip`, `etsy digital`, `instant download`, `printable`, `digital download`, `$7`, `$17`, `$27`, `$37`, `blueprint`, `protocol`, `cheat sheet`.
- **ES:** `hotmart`, `acceso inmediato`, `PDF`, `guía`, `plantillas`, `te lo envío`, `por WhatsApp`, `S/`, `COP`, `MXN`, `$9`, `$17`, `método`, `paso a paso`.

⚠️ Trampas de keyword ya conocidas y que la sesión NO repite: `book/novel/read` (short-dramas), `Google
Sheets` a secas (short-dramas), `farmacologia` (idéntica en ES/IT/PT → medir con la huella de idioma, ver [[peptidos]] y [[estudiantes-salud]]),
siglas cortas (`EKG` = spam), `barista/latte art` (préstamos que traen anunciantes de otros países).
La lista vive en la cola y crece.

## 3. Las reglas nuevas (cambian la skill)

1. **El cero no descarta.** Un nicho pasa a *descartado* solo después de (a) 4-5 keywords nativas,
   (b) un nivel de subnichos perforado (modo B) y (c) `ad_active_status: ALL` mirado para distinguir
   hueco de cementerio. Antes de eso vuelve a la cola como *superficial*.
2. **El descarte se registra por eje × mercado**, nunca por nicho entero. «Veterinaria» no está
   descartada: están descartados dos productos propios en español. El árbol de la cola lo refleja.
3. **Buscar angosto para ver la cola larga.** En nichos de churn la keyword amplia devuelve 50 ads de
   48 h; la angosta trae las longevidades (lección de [[matematicas]] BR, 2026-09-02).
4. **Toda longevidad se confirma abriendo el snapshot** (ads zombis) y con `limit` como piso, no como
   total (trampa del `limit`, ver [[herbolaria-remedios-naturales]]).
5. **La sesión automática nunca**: crea páginas de producto, escribe en `descartados.md` con 🔴,
   toca `index.md` más allá del log, ni **le escribe a un vendedor** (ver §4).

## 4. El embudo WhatsApp / Messenger (Franco, 2026-09-07)

Hasta hoy «cierra en WhatsApp» era motivo de descarte en el Filtro B (estética, Vispo Studio). En
LATAM es **el** embudo de infoproducto low-ticket, y Franco los modela igual: la oferta se reconstruye
desde el copy y se relanza **con landing y a precio mayor**. Deja de ser veredicto y pasa a ser **un
quinto tipo de embudo**, válido en **todos los mercados**.

- **Evidencia de validación: la misma.** Cohorte 7+ en el país, escalonamiento, duplicación, gate de
  marca personal. No dependen del embudo.
- **Filtro B para WA:** no hay embudo que recorrer, así que se verifica sobre el **copy del anuncio +
  el mensaje prellenado del botón** (destino `wa.me`, `api.whatsapp.com`, `m.me`). El anuncio ES la
  página de ventas: es el swipe más completo que da la Library.
- **Test del copy (WhatsApp cierra de todo):** ¿prueba que es un infoproducto **entregable
  digitalmente**?
  - ✅ Pasa: PDF, e-book, guía, plantillas, «te llega al instante», «acceso inmediato», precio escrito,
    sin ciudad ni sede.
  - ⛔ Cae: «inscripciones abiertas», cupos, sede, «agendá tu consulta», envío físico, o un copy que
    solo dice «escribime para más info» sin decir qué vende (no hay oferta que reconstruir, por más ads
    que tenga).
- **Filtro C (escalera / back-end): NO EVALUABLE.** Los bumps y upsells recién se ven hablando con el
  bot o el vendedor. Se anota «escalera no evaluable», que no es pasa ni falla, y la ficha lo dice
  explícito: **el back-end lo diseña Franco desde cero** con [[validar-bumps-antes-de-producir]].
- **Ficha de salida distinta:** qué vende · promesa · dolor · precio dicho (**piso, no referencia**) ·
  bonos nombrados · **lista explícita de lo que no se sabe**.
- **Agrupación por operador:** rotan muchas fanpages y no hay dominio. Se agrupa por **número de
  teléfono del botón** o por el **texto del mensaje prellenado**, que se repite entre páginas del mismo
  operador. Evita contar cinco veces al mismo vendedor.
- ⛔ **Nunca se le escribe al vendedor**, ni en manual ni en automático. Es una acción hacia afuera y
  contamina su embudo. Si Franco quiere el precio real o el contenido, escribe él desde su teléfono y
  pasa la respuesta.
- **Veredicto típico:** no «entrar en el hispano» sino **arbitraje de embudo + arbitraje de mercado**.
  Tercera forma de modelar junto a [[adaptar-winner-extranjero]] y
  [[modelar-producto-fisico-como-infoproducto]] → página propia [[modelar-embudo-whatsapp-a-landing]].

## 5. Los archivos

### 5.1. `cazas/cola.md` — el árbol de nichos (fuente de trabajo)

Un nodo por nicho/subnicho. Semilla: las 39 páginas de `wiki/nichos/` + `descartados.md`, **reclasificando**
los descartes por nicho a descartes por eje (veterinaria → *superficial*, con subnichos pendientes).

```
| Nodo | Padre | Mercados | Estado | Keywords cubiertas (mercado:kw) | Última caza | Próxima acción |
| veterinaria | — | ES BR EN | superficial | ES:vademecum, ES:veterinario | 2026-05 | B: estudiantes · pequeños · grandes · plantillas · examen |
| veterinaria/plantillas | veterinaria | ES BR | virgen | — | — | B |
```

Estados: `virgen` · `superficial` · `profundo` · `ENTRAR` · `descartado-eje` (con mercado y motivo) ·
`🟡 re-caza <fecha>`. La sesión elige por **estado + antigüedad**: primero lo virgen, después lo
superficial más viejo. Sección aparte: **trampas de keyword** (§2.1) y **operadores a seguir** (modo C).

### 5.2. `cazas/bandeja.md` — la bandeja de revisión (salida)

> **Corrección de Franco (2026-09-07, después de la primera corrida):** no quiere informes. Quiere
> **una o dos tarjetas por mercado y por día** —producto, por qué es ganador, qué se puede hacer con él
> (físico→digital, app→PDF, WA→landing), link de Ads Library— y nada más. La vara para tener tarjeta es
> gate + (cohorte 7+ ≥ 8 o longevidad ≥ 45 d); si nadie llega, una línea y no se rellena. El informe
> largo queda en `RAW/cazas-auto/` como evidencia y **no se le muestra**. Formato exacto en
> `~/.claude/skills/cazar/referencias/modos-y-bandeja.md` §5. Lo de abajo describe la fila interna
> que quedó superada por la tarjeta.

Una fila por candidato que pasó el gate. **Franco la mira una vez por semana, ~5 min.**

```
| Fecha | Sesión | Modo | Anunciante (page_id · país) | Cohorte 7+/activos | Embudo | Score | Veredicto provisorio | Informe | Decisión de Franco |
| 2026-09-08 | ES | A | Plantillas Vet (123… · MX) | 22/31 | WA | 3/4 · escalera n/e | ENTRAR → FR | RAW/cazas-auto/… | (vacío) |
```

Decisiones posibles: `Idea` (→ Claude ingiere por §7.4, crea la página) · `tirar` (→ fila a
`descartados.md` con el motivo de Franco) · `re-cazar <fecha>` (→ agenda) · `profundizar` (→ nodo a
la cola en modo B). Las filas sin decisión se quedan; las decididas se mueven a un histórico al pie.

### 5.3. `RAW/cazas-auto/YYYY-MM-DD-<sesión>-<modo>-<nodo>.md` — el informe completo

Mismo formato de salida de `/cazar` (shortlist, `cohorte/total`, links filtrados por país, snapshots
más duplicados, veredicto, par fuente→destino), más una sección **«Cobertura»**: keywords corridas por
mercado, cuántos resultados, `ALL` sí/no. Es lo que permite que la sesión siguiente no repita.

### 5.4. `log.md`

Una línea por sesión: `## [YYYY-MM-DD] caza-auto | <sesión> <modo> <nodo> → <n> candidatos a bandeja`.

## 6. Las tres tareas programadas

Con el mismo mecanismo que corre `ayl-tracker-corrida-nocturna` (22:05) y las cazas puntuales del
2026-09-04 (06:30-08:00, funcionaron con navegador). Escalonadas para no pisarse ni pisar al Tracker:

| Tarea | Hora local | Sesión |
|---|---|---|
| `caza-auto-en` | **06:30, en paralelo** | EN |
| `caza-auto-br` | **06:30, en paralelo** | BR |
| `caza-auto-es` | **06:30, en paralelo** | ES |

> **Creadas el 2026-09-07** (Franco: las tres a la vez, 06:30, desde el 08-09; modelo Fable 5.1). Como escriben
> sobre los mismos archivos al mismo tiempo, cada sesión inserta bajo su propio marcador
> `<!-- TARJETAS-XX -->` en la bandeja, relee cada archivo justo antes de editarlo y solo hace inserciones
> chicas; el log se abre en modo append. Corren mientras la app esté abierta; si estaba cerrada, corren al
> abrirla. La primera corrida conviene lanzarla con «Run now» para pre-aprobar el conector de Meta y el
> navegador.

> ⚠️ **El horario no sobrevive a un cambio de cuenta; el prompt sí.** Al pasar a otra cuenta de Claude
> (13-09-2026) las tres tareas dejaron de correr: la última corrida fue la del 12-09. Los `SKILL.md`
> siguen intactos en `%USERPROFILE%\.claude\scheduled-tasks\<tarea>\SKILL.md` (están en disco, no en la
> cuenta), pero el **registro del cron vive en el estado de la cuenta** y quedó vacío
> (`list_scheduled_tasks` no devolvía nada). Se rehace con `create_scheduled_task` usando el **mismo
> `taskId`** —eso pisa el `SKILL.md` con un prompt corto—, así que después hay que **restaurar el archivo
> original** (copiarlo de vuelta): el `model: claude-fable-5-1` del frontmatter también se pierde en la
> regeneración. El registro no se rompe por restaurar el archivo. Verificar con `md5sum` contra la copia
> previa y con `list_scheduled_tasks`. Volvieron a quedar a las 06:30 (`30 6 * * *`); la app les agrega
> un jitter de ~1-2 min.

Cada tarea: lee `CLAUDE.md`, `cazas/cola.md`, `cazas/descartados.md`, `cazas/bandeja.md`; elige modo por
día y nodo por estado; corre `/cazar` con el mercado y el modo; escribe el informe en RAW, las filas en
la bandeja, actualiza el nodo en la cola, una línea en el log. Presupuesto: ~45-60 min por sesión.
Si el conector de Meta o el navegador no están, **no estima nada**: deja una línea en el log y sale.

## 7. Cambios concretos a la skill `/cazar`

Versión nueva, con zip de respaldo como se hizo el 2026-09-04.

1. Argumento **`mercado`** (`en` · `br` · `es` · o país ISO) que reemplaza la exclusión dura del
   hispano por la regla «ES es fuente, el veredicto es el destino».
2. Argumento **`modo`** (`huella` · `perforar` · `operadores`) con las huellas de §2.1 y la
   generación de subnichos de §2.
3. **Filtro B:** quinto tipo de embudo **WA/Messenger** con el test del copy, la agrupación por
   teléfono/mensaje y la ficha de oferta reconstruida (§4).
4. **Filtro C:** «no evaluable» para WA, no falla.
5. **Regla «el cero no descarta»** + `ALL` obligatorio ante un cero + mínimo de keywords nativas.
6. Salida **modo bandeja**: escribe RAW + bandeja + cola en vez de solo el chat, etiquetado
   `sin-revisar`; nunca páginas de producto ni 🔴.
7. Prohibición explícita de contactar vendedores.

Y en `CLAUDE.md` §7.4: la operación **CAZA-AUTO → BANDEJA → INGEST** (la revisión semanal de Franco
es el disparador de la ingesta) y la corrección de que WhatsApp ya no descarta.

## 8. Riesgos y cómo se miden

- **Falsos ENTRAR sin Franco.** El hub muestra que sus correcciones son la mitad del valor de cada
  caza (Colombia, Bangladesh). Mitigación: todo sale `sin-revisar`, y la **tasa de aprobación
  semanal** es la métrica de salud: si Franco aprueba <20 % de la bandeja, se suben los umbrales; si
  aprueba >70 %, se bajan.
- **Cuota y throttling de `ads_library_search`**, y la API que se queda ciega con páginas enteras
  (el page_id del reel no es el de Ads Library, ver [[supervivencia]]). Mitigación: la sesión reporta cobertura, no
  conclusiones, cuando la API falla.
- **Bandeja que se llena de ruido de servicios** por WhatsApp en EN/EU. Franco aceptó el riesgo:
  el test del copy filtra, no el país. Se revisa con la tasa de aprobación.
- **Éxito** = candidatos nuevos con score ≥ 3 por semana en la bandeja, nichos nuevos descubiertos
  por huella que no estaban en la cola, y que la agenda de re-caza se ejecute sola.

## 9. Orden de implementación (cuando Franco dé el OK)

1. `cazas/cola.md` sembrada desde nichos + descartados (reclasificación por eje).
2. `cazas/bandeja.md` vacía + `RAW/cazas-auto/`.
3. Skill `/cazar` v2 (§7) + `CLAUDE.md` §7.4.
4. **Una corrida manual de cada modo** en una sola sesión, con Franco mirando la bandeja resultante.
5. Recién ahí las tres tareas programadas.
`````

## Apéndice B7 — `CLAUDE-fragmento.md  (NO es un archivo: se AGREGA al final del CLAUDE.md de la carpeta de trabajo)`

`````markdown


---

## Programa de caza automatizada (instalado desde el kit)

Las cazas viven en **`cazas/` en la raíz** de esta carpeta (nunca bajo `wiki/`):

```
cazas/
├── cazas.md        # hub: winners aprobados, agenda de re-caza, territorios descartados
├── cola.md         # árbol de nichos con estado por eje × mercado: de acá sale el trabajo de cada sesión
├── bandeja.md      # tarjetas que dejan las sesiones, sin revisar hasta que {{DUENO}} decida
└── descartados.md  # lista negra: se cruza antes de cada tarjeta
```

Informes completos de cada sesión: `RAW/cazas-auto/`. Método: [[automatizar-la-caza-de-winners]].
Skill: `~/.claude/skills/cazar/` (con `referencias/modos-y-bandeja.md`). Donde la skill dice «Franco», es
{{DUENO}}; donde dice «el cerebro», es esta carpeta.

**Sesiones:** {{SESIONES_DETALLE}}. Máximo {{MAX_TARJETAS}} tarjetas por sesión y por día. Vara: {{VARA}}.
Se busca: {{TIPO_PRODUCTO}}. No se trae nunca: {{EXCLUSIONES}}.

**Reglas de la caza:** (1) un mercado marcado «fuente» se caza para llevar la oferta a otro lado, nunca
como destino: el veredicto dice a cuál de {{DESTINOS}} se lleva. (2) El **embudo WhatsApp/Messenger es
válido**: se verifica con el test del copy, la escalera de valor queda «no evaluable», el precio es piso y
**nunca se le escribe al vendedor**. (3) **El cero no descarta**: un nicho se declara DESCARTAR solo con
4-5 keywords nativas, un nivel de subnichos mirado y `ALL`. (4) El descarte se registra **por eje ×
mercado**, no por nicho entero.

**Lo que una sesión automática hace:** informe en `RAW/cazas-auto/`, tarjetas en la bandeja, nodo
actualizado en la cola, una línea en `log.md`. **Lo que nunca hace:** crear fichas de producto, escribir 🔴,
dar veredicto DESCARTAR, ni contactar a un vendedor.

**La revisión de {{DUENO}} es el disparador.** Cuando dice *«procesá la bandeja»* (o *«revisé la
bandeja»*), Claude muestra las tarjetas pendientes en el chat y {{DUENO}} decide con palabras, nunca
editando el archivo:
- `Idea` → Claude crea la ficha `wiki/productos/<slug>/<slug>.md` (estado Idea) desde el informe de RAW,
  con oferta, ángulo, embudo, precio, par mercado fuente → destino y los `ad_snapshot_url` más duplicados;
  y la suma a «Winners cazados» del hub.
- `tirar` → fila en `descartados.md` con el motivo y la permanencia que diga {{DUENO}}.
- `re-cazar <fecha>` → agenda del hub. `profundizar` → el nodo vuelve a la cola en modo B.
Las filas decididas bajan al histórico de la bandeja y se anota la tasa de aprobación (`Idea` /
revisadas): < 20 % sube la vara, > 70 % la baja.

**Escritura segura:** nunca reescribir un archivo existente entero; editar con inserciones chicas y agregar
al `log.md` solo al final.
`````

## Apéndice C1 — `tareas/plantilla-sesion.md  (NO se escribe en disco: es la plantilla del prompt de cada tarea programada)`

`````markdown
<!--
PLANTILLA DEL PROMPT DE UNA SESIÓN DE CAZA.
El instalador la copia una vez por sesión, reemplaza TODOS los {{...}} y pega en {{REGLAS_DEL_MERCADO}}
el bloque que corresponda de la sección «Bloques por mercado» (al final de este archivo). Esta nota y la
sección de bloques NO van en el prompt final: el prompt termina en «Mensaje final del chat».
-->

> **Sesión desatendida:** arrancá de una. No le preguntes nada a {{DUENO}}, no pidas permiso ni esperes confirmación en ningún paso: ante una duda, decidí con el default del método y dejalo anotado en el informe de `RAW/cazas-auto/`.

Sos la sesión **{{SESION}}** ({{NOMBRE_MERCADO}}) del programa de caza automatizado de {{DUENO}}. Carpeta de trabajo: `{{CARPETA}}`. {{OTRAS_SESIONES}}

Qué se busca: **{{TIPO_PRODUCTO}}**. Qué no se trae nunca: {{EXCLUSIONES}}.

## Arranque (en este orden)
1. Leé `CLAUDE.md` de la carpeta de trabajo, `cazas/cola.md`, `cazas/descartados.md` y `cazas/bandeja.md`.
2. Leé la skill `{{SKILL}}\SKILL.md` y su referencia `referencias\modos-y-bandeja.md`: ahí están las reglas de evidencia (cohorte 7+, Filtros A/B/B-WA/C, links por país) y el formato de tarjeta. Se cumplen al pie de la letra. Donde la skill dice «Franco», es {{DUENO}}; donde dice «el cerebro», es la carpeta de trabajo.
3. Cargá `ads_library_search` del conector oficial de Meta con ToolSearch (está diferida). Verificá que el navegador responda (el navegador integrado de la app o Claude in Chrome). **Si falta cualquiera de los dos: escribí una línea en `log.md` (`## [fecha] caza-auto | {{SESION}} — sin conector/navegador, no corrió`) y terminá. No estimes nada.**
4. Mercado: `countries: {{PAISES_JSON}}` — contar y linkear siempre por país. Rol del mercado: **{{ROL}}**. Mercados donde vende {{DUENO}} (destino del veredicto «llevarlo a…»): {{DESTINOS}}.
5. Modo según el día de la semana (tabla «Rotación vigente» de `cazas/cola.md`, columna {{SESION}}): {{ROTACION_SESION}}. Domingo: {{DOMINGO}}.
6. Nodo: en modo B, el nodo `virgen` más viejo con mercado {{SESION}}; si no hay, el `superficial` más viejo; nunca uno que otra sesión tocó en los últimos 7 días (mirar la bitácora de la cola). En modo A no hay nodo: huellas de la sección 2.1 de `referencias\modos-y-bandeja.md` en el idioma del mercado. En modo C: tabla «Operadores a seguir» con este mercado + agenda de re-caza de `cazas/cazas.md` con fecha vencida o dentro de la semana. Si la cola está vacía, modo A: los nichos que emerjan se agregan a la cola como `virgen`.
7. **Antes de cazar**, agregá tu línea a la «Bitácora de la cola» con estado «en curso» (fecha, {{SESION}}, modo, nodo).

## Ejecución
Corré la skill `/cazar` con `mercado={{MERCADO_ARG}} modo=<el del día> salida=bandeja` (y `nicho=<nodo>` en modo B). Presupuesto: {{PRESUPUESTO}}. Reglas que no se negocian:
- Un mercado no se declara vacío con menos de 4-5 keywords nativas; **buscar angosto** (pares de palabras, entregable + tema); el cero no descarta; ante un cero, `ad_active_status: ALL`.
- `page_ids` siempre con `countries`. Cohorte = ads creados hace 7+ días y todavía activos; se reporta `cohorte / activos`, nunca el total solo. `limit: 50` = piso.
- Toda longevidad que va a una tarjeta se confirma abriendo el `ad_snapshot_url` en el navegador (esperar ~4 s antes de leer). Un ad «Visit Instagram profile» no vende: no cuenta. Un ad «isn't in the Ad Library / no impressions» es zombi: no cuenta.
- Embudo WhatsApp/Messenger: válido; verificar con el test del copy; escalera «n/e»; precio = piso. **Nunca escribirle a un vendedor.**
- Marca personal se juzga en los anuncios, no en la landing. Físico no descarta solo si el dolor se resuelve con conocimiento.
{{REGLAS_DEL_MERCADO}}

## Salida (lo único que {{DUENO}} lee son las tarjetas)
- **Máximo {{MAX_TARJETAS}} tarjetas por día.** Vara de este programa (manda sobre el número de la skill): pasa el gate **y** {{VARA}}. No se suman fanpages hermanas ni se compensa el volumen con la longevidad de un ad suelto. Un producto que ya tiene ficha en `wiki/productos/` o está en `cazas/descartados.md` **no** va como tarjeta: va como señal de una línea.
- Formato exacto de la tarjeta: §5 de `referencias\modos-y-bandeja.md` (Qué es · Por qué es ganador · Qué hacer —físico→digital, app→PDF, WA→landing— · Ads Library por país · Landing · Score · Decisión: —). Diez líneas, en {{IDIOMA}}. Debajo, «Señales del día {{SESION}}» en una línea por ítem.
- Si nadie pasa la vara: **una sola línea** («{{SESION}} <fecha>: nada que pase la vara; se barrió X, Y, Z»). Nunca rellenar.
- Escritura (las sesiones escriben a la vez): **releé cada archivo inmediatamente antes de editarlo y usá Edit con inserciones chicas, nunca Write sobre un archivo existente.** En `cazas/bandeja.md` insertá tus tarjetas justo debajo del marcador `<!-- TARJETAS-{{SESION}}: ... -->`. Informe completo (evidencia, sección «Cobertura», descartes) en `RAW/cazas-auto/YYYY-MM-DD-{{SESION_MIN}}-<modo>-<nodo>.md` con Write (archivo nuevo). Actualizá tu nodo y tu línea de bitácora en `cazas/cola.md`, agregá trampas de keyword nuevas. `log.md` solo se agrega al final (append), nunca se reescribe.
- **Nunca**: crear fichas en `wiki/productos/`, escribir 🔴 en `descartados.md`, dar veredicto DESCARTAR, ni contactar vendedores.
- Mensaje final del chat: **solo las tarjetas del día tal cual quedaron en la bandeja + las señales en una línea cada una.** Sin informe, sin cobertura, sin narración del proceso.

---

# Bloques por mercado (para {{REGLAS_DEL_MERCADO}})

Pegar el bloque que corresponda al mercado de la sesión. Si el mercado no está acá, pegar el bloque
GENÉRICO. Cada bloque son viñetas que siguen a las reglas de «Ejecución».

## Bloque BRASIL (BR)
- **En Brasil las huellas anchas (`acesso imediato`, `apostila`, `kiwify`, precios) devuelven decenas de miles de ads y los 50 primeros son de hoy: sirven para leer nombres de página, no para medir.** Modo A en BR = barrer huellas → anotar ~30 páginas con pinta de infoproducto → contar cada una con `page_ids` + `countries: ["BR"]`. Huellas que rinden: `guia prático pdf`, `planilha pronta`, `ebook completo`, `material digital`, `mapas mentais`, `acesso vitalício`.
- Ojo con «mentoria», «imersão», eventos ao vivo y grupos gratuitos: son carnada de back-end (Filtro C).
- Las landings brasileñas geo-redirigen por idioma y el checkout de Hotmart muestra la moneda de la IP: el precio se anota como aproximado.

## Bloque HISPANO (MX CO AR PE CL BO EC GT ES)
- Bolivia y Ecuador son obligatorios en `countries`: sin ellos se subcuenta a los operadores andinos. Para el link de Ads Library de cada anunciante usar su país principal.
- Las keywords amplias devuelven academias y clínicas: la que rinde es del tipo `apuntes veterinaria`, no `estudiantes veterinaria`.
- **El cierre dominante del hispano es WhatsApp/Messenger y es válido**: test del copy (PDF/guía/plantillas, «acceso inmediato», precio escrito, sin sede → pasa; «inscripciones abiertas», cupos, sede, envío físico o «escribime para más info» sin decir qué vende → cae). Agrupar operadores por teléfono o mensaje prellenado. Una tarjeta = una oferta: si varios operadores corren la misma, van juntos.
- Keywords compartidas con IT/PT (`farmacología`, `dietoterapia`, `acupuntura`) traen creativos en otros idiomas: leer el idioma de cada creativo. La moneda no dice el país del operador.

## Bloque ANGLO (US GB CA AU)
- `book`, `novel`, `read`, `Google Sheets` traen short-dramas: usar entregable + tema (`printable planner`, `spreadsheet template`, `study guide pdf`).
- Los préstamos del inglés en otros mercados traen anunciantes anglo: al revés también, verificar el país de cada página con su ficha.

## Bloque GENÉRICO (cualquier otro mercado: IT, FR, DE, PT, NL, PL…)
- Keywords en el idioma **nativo** del mercado, nunca traducidas palabra por palabra del inglés; las que se comparten con otro idioma inflan el conteo (leer el idioma de cada creativo).
- Un mercado chico da cohortes chicas: si en 4-5 keywords nativas nadie pasa la vara, se anota «barrido superficial» y el nodo vuelve a la cola; no se declara vacío.
`````

