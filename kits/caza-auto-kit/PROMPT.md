# Prompt — Caza automática de infoproductos ganadores

**Cómo usarlo:**
1. Descomprimí `caza-auto-kit-2026-09-26.zip` en cualquier lado (o dejalo en Descargas).
2. Abrí **Claude Code en la app de escritorio**, en una sesión nueva **parada en la carpeta donde querés
   que vivan tus cazas** (las tareas programadas corren en la carpeta de la sesión que las crea).
3. Completá la sección «MI CONFIGURACIÓN» de abajo. Lo que dejes vacío toma el valor por defecto.
4. Copiá desde la línea `=== INICIO DEL PROMPT ===` hasta el final y pegalo en el chat.

Antes: tené conectado el **conector oficial de Meta Ads** en Claude (con al menos una cuenta
publicitaria) — es el que busca en la Biblioteca de Anuncios, solo lectura, no toca tus campañas.

---

=== INICIO DEL PROMPT ===

Instalá y programá el **programa de caza automatizada de infoproductos ganadores** con el kit
`caza-auto-kit`. Primero leé mi configuración; después seguí las instrucciones de instalación en orden.

## MI CONFIGURACIÓN  (lo que está entre corchetes lo cambio yo; vacío = default)

**1. Cómo me llamo** (así me nombran las tarjetas y las reglas): [          ]
   → default: «el dueño»

**2. Carpeta de trabajo** (donde viven `cazas/`, `RAW/` y `log.md`): [          ]
   → default: la carpeta donde está abierta esta sesión

**3. Dónde está el kit** (zip o carpeta descomprimida): [          ]
   → default: buscar `caza-auto-kit*` en mi carpeta Descargas

**4. Mercados que se cazan** — una sesión diaria por fila. Borrá, cambiá o agregá filas (máximo 4).
   Rol: `destino` = también vendo ahí · `fuente` = solo lo espío para llevar la oferta a otro lado.

   | Sesión | Países (códigos ISO-2)                   | Rol     |
   |--------|------------------------------------------|---------|
   | [EN]   | [US, GB]                                 | [destino] |
   | [BR]   | [BR]                                     | [fuente]  |
   | [ES]   | [MX, CO, AR, PE, CL, BO, EC, GT, ES]     | [fuente]  |

**5. Mercados donde yo vendo** (a dónde se propone llevar cada ganador): [          ]
   → default: los mercados con rol `destino` de la tabla

**6. Qué tipo de producto busco:** [infoproducto digital de bajo ticket: PDF, guías, plantillas, planners, mini-cursos grabados]

**7. Qué no quiero ver nunca:** [marca personal (la cara del dueño vende), producto físico cuyo mecanismo es el objeto, servicios, mentorías y cursos en vivo]

**8. Nichos por donde arrancar** (opcional, uno por línea; se cargan como `virgen` en la cola): 
   [          ]
   → default: vacío — las sesiones arrancan descubriendo por formato y llenan la cola solas

**9. Horario:** [06:30]  ·  **Días:** [todos]   (ej.: «lunes a viernes»)

**10. Tarjetas por mercado y por día (máximo):** [2]

**11. Vara para que un anunciante sea tarjeta:** [10] ads con **7+ días** activos de una misma página (page_id)

**12. El domingo cada sesión:** [hace mantenimiento de la cola]   (alternativa: «caza igual»)

**13. Modelo:** [Opus 5.5]   (alternativa: «Sonnet 5», más barato y menos fino verificando)
   ⚠️ Cada sesión dura ~45-60 min y gasta uso de tu plan de Claude. Con un plan chico, arrancá con 1 sesión.

**14. Idioma de las tarjetas:** [español]

**15. Que las sesiones corran sin pedir permisos (bypass):** [no]
   → `no` = aprobás una vez con «Run now» y marcás «Always allow» · `sí` = Claude lo configura y hay que
   cerrar y reabrir la app

---

## INSTRUCCIONES DE INSTALACIÓN PARA CLAUDE (no editar)

Trabajás en Windows con rutas absolutas. Hacé los pasos en orden. **Preguntame solo lo que bloquee**
(máximo 2 preguntas, con la opción recomendada primero); todo lo demás toma el default de arriba y me lo
avisás en el cierre. Nunca sobrescribas un archivo mío que ya exista: si existe, dejalo y avisá.

### 0. Chequeos previos
- **App de escritorio:** cargá con ToolSearch la herramienta `create_scheduled_task` (MCP
  `scheduled-tasks`). Si no existe, pará y decime que las tareas programadas solo corren en Claude Code
  de la app de escritorio.
- **Carpeta:** si en el punto 2 puse una carpeta distinta de la de esta sesión, pará y decime que abra una
  sesión nueva parada en esa carpeta y vuelva a pegar el prompt (las tareas corren en la carpeta de la
  sesión que las crea).
- **Conector de Meta:** buscá con ToolSearch `ads_library_search`. **Navegador:** verificá que responda el
  navegador integrado de la app (herramientas `Claude_Browser`) o Claude in Chrome. Si falta alguno,
  seguí instalando igual y avisámelo al final con cómo conectarlo: sin ellos las sesiones no corren.
- **Kit:** ubicalo (punto 3). Si es zip, descomprimilo en una carpeta temporal. Tiene que traer
  `skills/cazar/`, `carpeta/`, `tareas/plantilla-sesion.md`.

### 1. La skill `cazar`
Copiá `skills/cazar/` del kit a `%USERPROFILE%\.claude\skills\cazar\`. Si ya existe, antes hacé un
respaldo al lado (`cazar-respaldo-<fecha>`). Tienen que quedar `SKILL.md` y
`referencias\modos-y-bandeja.md`. No la edites: las diferencias de mi configuración van en los prompts de
las sesiones.

### 2. Los archivos de la carpeta de trabajo
Copiá lo de `carpeta/` del kit a mi carpeta de trabajo, respetando la estructura (`cazas/`, `RAW/cazas-auto/`,
`wiki/estrategias/`), y reemplazá **todos** los `{{...}}`:
- `{{DUENO}}` → punto 1. `{{MAX_TARJETAS}}` → punto 10. `{{VARA}}` → «cohorte de **N o más** ads con 7+
  días activos de un solo page_id» (N = punto 11). `{{TIPO_PRODUCTO}}` → punto 6. `{{EXCLUSIONES}}` →
  punto 7. `{{DESTINOS}}` → punto 5.
- `{{SESIONES}}` → los códigos de sesión separados por « · ». `{{SESIONES_DETALLE}}` → una frase por sesión
  con países y rol.
- `{{MARCADORES}}` (bandeja) → una línea por sesión:
  `<!-- TARJETAS-<SESIÓN>: la sesión <SESIÓN> inserta sus tarjetas del día justo debajo de esta línea -->`,
  con una línea en blanco entre marcadores.
- `{{NODOS}}` (cola) → una fila por nicho del punto 8:
  `| <nicho> | — | <todas las sesiones> | \`virgen\` | — | **B**: perforar subnichos |`. Si el punto 8 está
  vacío, dejá una fila `| (vacío: las sesiones arrancan en modo A) | | | | | |`.
- `{{EXCLUSIONES_FILAS}}` (descartados) → dejalo vacío (borrá la línea).
- `{{ROTACION}}` (cola) → la tabla del paso 4.
- `CLAUDE-fragmento.md` no se copia como archivo: se **agrega al final** del `CLAUDE.md` de mi carpeta (si
  no existe, se crea con ese contenido). Nunca reescribas un `CLAUDE.md` existente.
- Si no hay `log.md`, crealo con la línea `# Log`. Agregale al final:
  `## [<fecha de hoy>] caza | Programa de caza automatizado instalado desde el kit`.
- Al terminar, buscá `{{` en toda la carpeta de trabajo: no puede quedar ninguno.

### 3. Esfuerzo
En `<carpeta de trabajo>\.claude\settings.local.json` dejá `"effortLevel": "high"` (si el archivo existe,
agregá la clave sin tocar el resto).

### 4. La rotación de modos
Tres modos: **A huella** (descubrir por formato) · **B perforar** (bajar un nicho un nivel) · **C
operadores** (seguir fábricas y la agenda de re-caza). Lunes a sábado, la sesión 1 hace A B C A B C; la
sesión 2 corre la secuencia un lugar (B C A B C A); la sesión 3 dos lugares (C A B C A B); la 4 igual que
la 1. Así cada día hay modos distintos en paralelo. El sábado, «C operadores» se escribe «C agenda».
Domingo: según el punto 12 — mantenimiento = «lint de la cola: nodos sin tocar >30 d, 🟡 vencidos,
re-mediciones con fecha cumplida, y nada más»; si caza igual, sigue la secuencia. Si en el punto 9 excluí
días, esos días no llevan modo. Armá la tabla `| Día | <sesión 1> | <sesión 2> | … |` para la cola.

### 5. Las tareas programadas (una por sesión)
Para cada fila del punto 4:
1. Copiá el cuerpo de `tareas/plantilla-sesion.md` (sin el comentario inicial y **sin** la sección
   «Bloques por mercado»: el prompt termina en «Mensaje final del chat») y reemplazá:
   `{{SESION}}` (código, ej. `EN`) · `{{SESION_MIN}}` (minúscula) · `{{NOMBRE_MERCADO}}` (ej. «anglo US/GB») ·
   `{{CARPETA}}` (ruta absoluta) · `{{SKILL}}` (`%USERPROFILE%\.claude\skills\cazar` con la ruta real) ·
   `{{DUENO}}` · `{{OTRAS_SESIONES}}` («Trabajás en paralelo con las sesiones X e Y, que corren a la misma
   hora.» o vacío si es una sola) · `{{TIPO_PRODUCTO}}` · `{{EXCLUSIONES}}` · `{{PAISES_JSON}}` (ej.
   `["US","GB"]`) · `{{ROL}}` («destino y fuente» o «fuente: el veredicto de cada tarjeta dice a cuál de
   mis mercados se lleva») · `{{DESTINOS}}` · `{{ROTACION_SESION}}` (la columna de esa sesión, en una
   línea: «Lun A huella · Mar B perforar · …») · `{{DOMINGO}}` · `{{MERCADO_ARG}}` (`en` si son US/GB,
   `br` si es BR, `es` si es el bloque hispano; si no, los códigos ISO-2 separados por coma) ·
   `{{PRESUPUESTO}}` («45-60 minutos») · `{{MAX_TARJETAS}}` · `{{VARA}}` · `{{IDIOMA}}`.
2. En `{{REGLAS_DEL_MERCADO}}` pegá el bloque de «Bloques por mercado» que corresponda (BRASIL, HISPANO,
   ANGLO o GENÉRICO). Si la sesión mezcla mercados, pegá los bloques que apliquen.
3. Verificá que el prompt no tenga ningún `{{`.
4. Creá la tarea con `create_scheduled_task`: `taskId` = `caza-auto-<sesión en minúscula>`, `title` =
   `Caza automática · <SESIÓN> (<nombre del mercado>)`, `description` = «Sesión diaria de caza (<países>):
   corre /cazar en el modo del día y deja hasta N tarjetas en cazas/bandeja.md», `cronExpression` con la
   hora y los días del punto 9 (ej. 06:30 todos los días = `30 6 * * *`; lunes a viernes = `30 6 * * 1-5`),
   `prompt` = el texto armado.
5. Abrí `%USERPROFILE%\.claude\scheduled-tasks\<taskId>\SKILL.md` y agregá en el frontmatter, debajo de
   `description:`, la línea `model: claude-opus-5-5` (o `model: claude-sonnet-5` si en el punto 13 elegí
   Sonnet). Verificá con `list_scheduled_tasks` que las tareas estén activas y con el horario correcto.

### 6. Permisos
- **Si el punto 15 es `no`:** lanzá cada tarea una vez ahora con `run_scheduled_task` y decime que vaya a
  la sección **Scheduled** de la barra lateral, abra cada corrida y apruebe con «Always allow» el
  conector de Meta, el navegador y las lecturas/escrituras de la carpeta. Si no, la primera corrida
  programada se queda esperando un permiso.
- **Si es `sí`:** buscá el `scheduled-tasks.json` que contiene mis `taskId` en
  `%APPDATA%\Claude\claude-code-sessions\` (hay uno por cuenta y organización), hacé un respaldo al lado y
  poné `"permissionMode": "bypassPermissions"` en cada tarea de caza, sin tocar lo demás. Decime que
  **cierre la app por completo y la vuelva a abrir enseguida**: la app lo tiene en memoria y cualquier
  guardado previo al reinicio lo pisa. Después del reinicio, verificá que el campo siga ahí.

### 7. Cierre (corto)
Decime en pocas viñetas: qué quedó instalado y dónde; las tareas con su horario; que corren **mientras la
app esté abierta** (si estaba cerrada, corren al abrirla); qué falta que haga yo (conector, permisos,
reinicio); y cómo se usa:
- cada mañana quedan hasta N tarjetas por mercado en `cazas/bandeja.md` y en el chat de cada tarea;
- una vez por semana digo **«procesá la bandeja»** y decido cada tarjeta con palabras: `Idea` · `tirar` ·
  `re-cazar <fecha>` · `profundizar`. No edito la bandeja a mano;
- si cambio de cuenta de Claude, las tareas dejan de correr: se vuelven a crear con el mismo `taskId` y se
  restaura el `SKILL.md` de cada una (el prompt vive en disco, el horario en la cuenta).
