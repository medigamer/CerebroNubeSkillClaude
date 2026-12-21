# Masterprompt — Caza automática de infoproductos ganadores (versión con entrevista)

**Cómo usarlo (para el estudiante):**
1. Descomprimí el zip `caza-auto-kit-*.zip` en cualquier lado (o dejalo en Descargas).
2. Tené conectado en Claude el **conector oficial de Meta Ads** (con al menos una cuenta publicitaria).
   Es el que busca en la Biblioteca de Anuncios: solo lectura, no toca tus campañas.
3. Abrí **Claude Code en la app de escritorio**, en una sesión nueva **parada en la carpeta donde querés
   que vivan tus cazas** (las tareas programadas corren en la carpeta de la sesión que las crea).
4. Copiá desde `=== INICIO DEL PROMPT ===` hasta el final y pegalo en el chat. Claude te va a hacer
   **tres preguntas** (mercados, horario, nichos a excluir) y después instala todo solo.

---

=== INICIO DEL PROMPT ===

Instalá y programá el **programa de caza automatizada de infoproductos ganadores** con el kit
`caza-auto-kit`. Trabajás en Windows con rutas absolutas. **Antes de instalar nada, hacme la entrevista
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
- **Kit:** buscá `caza-auto-kit*` en mi carpeta Descargas; si es zip, descomprimilo en una carpeta temporal.
  Tiene que traer `skills/cazar/`, `carpeta/` y `tareas/plantilla-sesion.md`.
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
Copiá `skills/cazar/` del kit a `%USERPROFILE%\.claude\skills\cazar\`. Si ya existe, antes hacé un
respaldo al lado (`cazar-respaldo-<fecha>`). Tienen que quedar `SKILL.md` y
`referencias\modos-y-bandeja.md`. No la edites.

### 2. Los archivos de la carpeta de trabajo
Copiá lo de `carpeta/` del kit a mi carpeta de trabajo respetando la estructura (`cazas/`,
`RAW/cazas-auto/`, `wiki/estrategias/`) y reemplazá **todos** los `{{...}}`:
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
1. Copiá el cuerpo de `tareas/plantilla-sesion.md` (sin el comentario inicial y **sin** la sección «Bloques
   por mercado»: el prompt termina en «Mensaje final del chat») y reemplazá: `{{SESION}}` · `{{SESION_MIN}}`
   · `{{NOMBRE_MERCADO}}` · `{{CARPETA}}` · `{{SKILL}}` (ruta real de `%USERPROFILE%\.claude\skills\cazar`)
   · `{{DUENO}}` · `{{OTRAS_SESIONES}}` («Trabajás en paralelo con las sesiones X e Y, que corren a la misma
   hora.» o vacío) · `{{TIPO_PRODUCTO}}` · `{{EXCLUSIONES}}` · `{{PAISES_JSON}}` (ej. `["US","GB"]`) ·
   `{{ROL}}` («destino y fuente» o «fuente: el veredicto de cada tarjeta dice a cuál de mis mercados se
   lleva») · `{{DESTINOS}}` · `{{ROTACION_SESION}}` (la columna de esa sesión en una línea) · `{{DOMINGO}}`
   · `{{MERCADO_ARG}}` (`en` si son US/GB, `br` si es BR, `es` si es el bloque hispano; si no, los ISO-2
   separados por coma) · `{{PRESUPUESTO}}` («45-60 minutos») · `{{MAX_TARJETAS}}` · `{{VARA}}` · `{{IDIOMA}}`.
2. Agregá el párrafo de **nichos excluidos** debajo de «Qué no se trae nunca» (sección de arriba).
3. En `{{REGLAS_DEL_MERCADO}}` pegá el bloque de «Bloques por mercado» que corresponda (BRASIL, HISPANO,
   ANGLO o GENÉRICO). Si la sesión mezcla mercados, pegá los que apliquen.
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
