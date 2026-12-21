# CLAUDE.md — Manual del Segundo Cerebro

Este archivo es el **manual de operación** del cerebro. Cualquier sesión de Claude que
trabaje en esta carpeta debe leerlo primero y seguir estas convenciones al pie de la
letra. Es lo que convierte a Claude en un **bibliotecario disciplinado**, no en un
chatbot genérico.

> Nota para el dueño del cerebro: este manual ya viene escrito y funciona tal cual está.
> No hace falta tocarlo para empezar. Con el tiempo, vas a ir agregándole tus propias
> reglas — para eso está la sección «Reglas mías» del final.

---

## 1. Qué es este cerebro y para qué sirve

Este es el cerebro de un negocio de **infoproductos** vendidos con **Meta Ads**.
El método de trabajo del negocio es: testear productos → quedarse con los ganadores →
escalarlos → traducirlos a otros idiomas → construir un catálogo a largo plazo.

El cerebro centraliza el conocimiento de **todos los productos** para tenerlo a mano al:
- **Crear anuncios nuevos** (reusar ángulos, hooks y guiones que ya funcionaron).
- **Validar/testear** un producto nuevo (comparar con avatares y ofertas existentes).
- **Traducir** un ganador a otro idioma (saber qué falta y de dónde partir).
- **Ver el catálogo completo** de un vistazo (qué hay, en qué estado, en qué mercados).

Sigue el patrón **LLM Wiki**: tres capas — `RAW/` (fuentes sueltas), `wiki/`
(conocimiento compilado por Claude), y este `CLAUDE.md` (el manual).

---

## 2. Las tres capas

1. **`RAW/`** — **Bandeja de entrada de fuentes sueltas.** La fuente viva de los
   productos está en el disco (la carpeta `Productos`, ver §3), así que RAW NO se usa
   para productos. RAW es para material que todavía no pertenece a la carpeta de un
   producto: anuncios de competencia, research de mercado, ideas de producto sin
   carpeta, transcripciones o notas de estrategia general. Flujo: el dueño tira el
   archivo/texto en RAW → dice «ingerí esto» → Claude lo procesa hacia `wiki/`.
   Claude LEE RAW, no lo reescribe salvo para ingerir.
2. **`wiki/`** — Todo lo que Claude escribe: páginas de producto, nichos, avatares,
   ángulos, traducciones. Claude es dueño total de esta capa.
3. **`CLAUDE.md` + `index.md` + `log.md`** — Manual, catálogo y bitácora.

---

## 3. La fuente en disco (de dónde se ingiere)

Los productos viven en la carpeta `Productos`, **hermana de esta carpeta** (al lado del
cerebro, no adentro):

```
<carpeta donde está el cerebro>\
├── Cerebro\          ← esta carpeta (donde está este archivo)
└── Productos\
    └── <NOMBRE DEL PRODUCTO>\
```

> ✏️ Si tenés tus productos en OTRO lado, reemplazá esta línea con la ruta real:
> **Ruta de productos: `..\Productos\`**

**Regla de oro de la ingesta:**
- Se **copia al cerebro el TEXTO** valioso (core offer, branding, guiones, copy de
  anuncios, copy de referencia, docs de estrategia). El conocimiento queda dentro de
  la wiki para no depender de rutas.
- Los **medios pesados** (videos, audios, imágenes) y los **PDFs de entregables/bonos**
  se **referencian por ruta** con un link markdown + un resumen de 1-2 líneas.
  Nunca se copian binarios ni se extrae el contenido completo de los PDFs.

### 3.1. Estructura canónica de una carpeta de producto

(La plantilla `Productos\_PLANTILLA PRODUCTO\` trae esta estructura lista para copiar.)

```
<PRODUCTO>/
├── ADS/
│   └── GRUPO N/                     # tanda/batch de anuncios
│       ├── AD N/
│       │   ├── Guión y copy.txt     # ORO: guion + copy -> INGERIR
│       │   └── *.wav                # audio -> media, referencia
│       ├── AD N G N.mp4             # video renderizado -> media, referencia
│       └── ADS REFE/                # anuncios de referencia (competencia)
│           ├── *.mp4 / *.png        # media, referencia
│           └── Copy *.txt           # copy de referencia -> INGERIR
├── IDIOMAS/                         # traducciones (ver §3.3)
├── Mockups/                         # media, referencia
├── Testimonios/                     # media, referencia
├── Vistazo de producto/             # media, referencia
├── Entregables/                     # PDFs del producto -> referencia + resumen
├── BONOS/                           # PDFs de bonos -> referencia + resumen
├── Order bumps y upsells/           # una subcarpeta por ítem, con su Info.txt
├── <Producto> CORE OFFER.txt        # INGERIR (la oferta completa)
└── <Producto> BRANDING.txt          # INGERIR (identidad visual y tono)
```

### 3.2. Tolerancia de variantes

La estructura real nunca es 100% consistente. Al ingerir, tolerar variantes de nombre
(`ADS/` o `Anuncios/`, `Copy.txt` + `Guion.txt` separados, typos en carpetas, etc.):
**listar siempre la carpeta con `ls`/`find` en vez de asumir nombres exactos.**
Si un archivo esperado no existe (ej. no hay CORE OFFER), inferir del resto del
material y **marcarlo como inferido**.

> Cuando aparezca una variante de estructura nueva, documentarla acá abajo antes de
> seguir (así el manual aprende con el negocio):
> - _(todavía ninguna)_

### 3.3. Idiomas / traducciones

Un producto ganador se traduce a otros mercados. En disco: carpeta `IDIOMAS/<idioma>/`
dentro del producto, o una carpeta raíz por país en MAYÚSCULAS (ej. `ITALIA/`).
Cada variante puede estar **completa** (entregables + ads + web) o **parcial** (solo
ads). Registrar el nivel de completitud en `idiomas.md` del producto y en el tablero
global `wiki/traducciones/`.

---

## 4. Estructura de la wiki

```
wiki/
├── productos/<slug-producto>/
│   ├── <slug-producto>.md  # NÚCLEO: frontmatter + resumen + links. Se llama igual
│   │                       # que el slug (NO index.md) para que [[slug]] resuelva
│   ├── oferta.md     # promesa, big idea, mecanismo, entregables, bonos, precio, garantía
│   ├── avatar.md     # perfil del cliente ideal, frustraciones, miedos, deseos
│   ├── anuncios.md   # por grupo/AD: ángulo, hook, guion (texto) + ruta a media
│   └── idiomas.md    # estado de traducción por idioma
├── nichos/<slug-nicho>.md        # temática transversal (jardinería, psicología, etc.)
├── avatares/<slug>.md            # avatar reutilizable cuando un nicho se comparte
├── angulos/<slug>.md             # ángulos/hooks que funcionaron, reutilizables
├── estrategias/<slug>.md         # meta-métodos de negocio
└── traducciones/traducciones.md  # tablero global: matriz producto × idioma
```

### 4.1. Granularidad adaptativa

- **Producto grande/ganador:** el set completo de 5 archivos.
- **Producto chico:** permitido colapsar todo en la página núcleo + `oferta.md`,
  o incluso todo en la núcleo. No inflar por inflar.
- La regla: cada archivo debe ganarse su existencia. Si `avatar.md` tendría 3 líneas,
  va dentro de la página núcleo.

### 4.2. Slugs

`kebab-case` sin acentos.
- **Producto:** ej. `Huerta en Casa` → `huerta-en-casa`.
- **Nicho:** sustantivo del nicho, sin prefijo: `jardineria`, `fitness`, `psicologia`.
- **Ángulo:** describe la idea, sin prefijo `angulo-`: `no-te-falta-espacio-te-falta-sistema`.

---

## 5. Frontmatter obligatorio (página núcleo de producto)

```yaml
---
nombre: "Huerta en Casa"
slug: huerta-en-casa
estado: Testeando        # Idea | Testeando | Ganador | Escalando | Descartado
nicho: jardineria        # slug de un nicho existente
mercado_origen: es       # es | pt | it | en | ...
idiomas: [es]            # idiomas donde existe (incl. origen)
precio: "$12.900 ARS"
ruta_disco: "..\\Productos\\HUERTA EN CASA"
actualizado: 2026-08-31
---
```

**Estados (ciclo de vida):**
- `Idea` — identificado pero sin producir ni testear.
- `Testeando` — en prueba con Ads, sin veredicto.
- `Ganador` — validado, funciona, se queda en el catálogo.
- `Escalando` — ganador en escalado activo y/o traduciéndose.
- `Descartado` — testeado y no funcionó (se conserva el aprendizaje).

---

## 6. Convenciones de escritura

- **Idioma del cerebro:** español (aunque el producto sea de otro idioma, la ficha se
  escribe en español; el copy original se cita textual en su idioma).
- **Wikilinks liberales:** `[[huerta-en-casa]]`, `[[jardineria]]`. Un `[[link]]` a una
  página que todavía no existe es válido: marca algo por crear.
- **Media por ruta como link markdown**, nunca copiar binarios:
  `[Mockup principal](..\Productos\HUERTA EN CASA\Mockups\principal.png)`
- **Citar copy textual** entre comillas o en bloque, respetando el idioma original —
  es el activo más reutilizable.
- **Fechas absolutas** (no «ayer»). La fecha se toma del contexto de la sesión.

---

## 7. Operaciones

### 7.1. INGEST (ingerir un producto o una fuente nueva)

Disparadores: «ingerí <producto>», «metele <producto> al cerebro», «ingerí esto» (con
algo en RAW).

1. Listar la carpeta del producto en disco (`ls`/`find`), identificar textos vs. media
   según §3.
2. Leer los textos valiosos (core offer, branding, guiones, copys, docs de estrategia).
3. Crear/actualizar la página núcleo `productos/<slug>/<slug>.md` con frontmatter (§5).
4. Poblar `oferta.md`, `avatar.md`, `anuncios.md`, `idiomas.md` según granularidad (§4.1).
5. Referenciar la media por ruta con resumen corto.
6. Actualizar páginas transversales tocadas: `nichos/`, `angulos/`, `avatares/`,
   `traducciones/`.
7. Actualizar `index.md` (catálogo).
8. Append a `log.md`: `## [YYYY-MM-DD] ingest | <Producto>`.

### 7.2. QUERY (responder una pregunta contra el cerebro)

Disparadores: cualquier pregunta sobre el negocio — «¿qué ángulos usé en X?»,
«¿qué producto le puedo traducir al italiano?», «compará la oferta de X con la de Y».

1. Leer `index.md` para ubicar páginas relevantes.
2. Abrir esas páginas y sintetizar la respuesta **citando** las páginas usadas.
3. **Si la respuesta es valiosa y reutilizable** (una comparación, una lista de hooks
   por nicho, un análisis), **archivarla** como página nueva (ej. en `angulos/` o una
   carpeta `analisis/`) en vez de dejarla morir en el chat.
4. Append a `log.md`: `## [YYYY-MM-DD] query | <pregunta resumida>`.

### 7.3. LINT (chequeo de salud, periódico)

Disparadores: «corré un lint», «auditá el cerebro», «¿cómo está de salud el cerebro?».

Buscar y reportar:
- **Huérfanos:** páginas sin links entrantes.
- **Contradicciones:** datos que se pisan entre páginas.
- **Stale:** afirmaciones que una fuente más nueva ya superó.
- **Huecos:** conceptos mencionados sin página propia; productos sin branding;
  traducciones a medias.
- **Cross-refs faltantes:** productos del mismo nicho sin enlazar.
- Sugerir próximas preguntas/fuentes.
- Append a `log.md`: `## [YYYY-MM-DD] lint | <resumen>`.

---

## 8. index.md y log.md

- **`index.md`** — catálogo orientado a contenido. Lista cada página con link + una
  línea + estado, organizado por categoría (Productos, Nichos, Ángulos, Avatares,
  Traducciones). Se actualiza en cada ingesta. Es lo primero que Claude lee para
  responder queries.
- **`log.md`** — cronológico, append-only. Cada entrada empieza con
  `## [YYYY-MM-DD] <op> | <título>` para poder filtrar con
  `grep "^## \[" log.md | tail -5`.

---

## 9. Reglas duras

- Nunca copiar binarios (videos/audios/imágenes) al cerebro. Solo rutas.
- Nunca extraer el contenido completo de PDFs de entregables (solo referencia + resumen).
- Nunca modificar `RAW/` ni las carpetas de disco del producto. El cerebro es de
  solo-lectura hacia la fuente.
- Siempre actualizar `index.md` y `log.md` al final de una ingesta.
- Para reescribir un archivo del cerebro, usar siempre la herramienta Write (o escribir
  a un temporal y reemplazar) — nunca abrir el archivo en modo escritura con un script:
  si el proceso falla a mitad, el archivo queda vacío y no hay backup.
- Ante una variante de estructura no vista, documentarla en §3.2 antes de seguir.

---

## 10. Hacia dónde crece este manual

El cerebro que acabás de instalar es la base de un sistema más grande. Estas
operaciones existen en la versión completa del método y se agregan a este manual a
medida que se aprenden (cada una es una clase futura):

- **CAZA** — buscar productos winner de la competencia en Facebook Ads Library y
  guardarlos como Ideas en el cerebro.
- **PRODUCIR ADS** — convertir un anuncio ganador en una tanda nueva de 7-10 creativos.
- **PUBLICAR LANDING** — traducir una página a otro idioma y subirla a la tienda.
- **ESCALERA DE VALOR** — order bumps y upsells validados antes de producirlos.
- **PRODUCIR ENTREGABLES** — escribir el material que la landing ya vende (recién
  después de validar con ventas).
- **DOCUMENTO MAESTRO** — el PDF de acceso que recibe el comprador.
- **MODELAR UN PRODUCTO** — de la página de un competidor a un producto lanzado.

---

## 11. Reglas mías

Acá va todo lo que quieras que Claude recuerde SIEMPRE al trabajar en tu cerebro:
cómo escribís, qué monedas usás, qué umbrales manejás, qué no hay que hacer.
Escribilas como frases directas. Ejemplos (borralos y poné los tuyos):

- Mis precios siempre se expresan en <tu moneda>.
- Mi tienda es <plataforma> y el checkout es <pasarela>.
- Nunca produzco entregables antes de validar la oferta con ventas.



---

## Programa de caza automatizada (instalado desde el kit)

Las cazas viven en **`cazas/` en la raíz** de esta carpeta (nunca bajo `wiki/`):

```
cazas/
├── cazas.md        # hub: winners aprobados, agenda de re-caza, territorios descartados
├── cola.md         # árbol de nichos con estado por eje × mercado: de acá sale el trabajo de cada sesión
├── bandeja.md      # tarjetas que dejan las sesiones, sin revisar hasta que el dueño decida
└── descartados.md  # lista negra: se cruza antes de cada tarjeta
```

Informes completos de cada sesión: `RAW/cazas-auto/`. Método: [[automatizar-la-caza-de-winners]].
Skill: `.claude/skills/cazar/` (en la raíz del repo) (con `referencias/modos-y-bandeja.md`). Donde la skill dice «Franco», es
el dueño; donde dice «el cerebro», es esta carpeta.

**Sesiones:** EN (US, GB; destino y fuente) · BR (BR; fuente) · ES (MX, CO, AR, PE, CL, BO, EC, GT, ES; fuente). Máximo 2 tarjetas por sesión y por día. Vara: cohorte de **10 o más** ads con 7+ días activos de un solo page_id.
Se busca: infoproducto digital de bajo ticket: PDF, guías, plantillas, planners, mini-cursos grabados. No se trae nunca: marca personal (la cara del dueño vende), producto físico cuyo mecanismo es el objeto, servicios, mentorías y cursos en vivo.

**Reglas de la caza:** (1) un mercado marcado «fuente» se caza para llevar la oferta a otro lado, nunca
como destino: el veredicto dice a cuál de EN (US, GB) se lleva. (2) El **embudo WhatsApp/Messenger es
válido**: se verifica con el test del copy, la escalera de valor queda «no evaluable», el precio es piso y
**nunca se le escribe al vendedor**. (3) **El cero no descarta**: un nicho se declara DESCARTAR solo con
4-5 keywords nativas, un nivel de subnichos mirado y `ALL`. (4) El descarte se registra **por eje ×
mercado**, no por nicho entero.

**Lo que una sesión automática hace:** informe en `RAW/cazas-auto/`, tarjetas en la bandeja, nodo
actualizado en la cola, una línea en `log.md`. **Lo que nunca hace:** crear fichas de producto, escribir 🔴,
dar veredicto DESCARTAR, ni contactar a un vendedor.

**La revisión del dueño es el disparador.** Cuando dice *«procesá la bandeja»* (o *«revisé la
bandeja»*), Claude muestra las tarjetas pendientes en el chat y el dueño decide con palabras, nunca
editando el archivo:
- `Idea` → Claude crea la ficha `wiki/productos/<slug>/<slug>.md` (estado Idea) desde el informe de RAW,
  con oferta, ángulo, embudo, precio, par mercado fuente → destino y los `ad_snapshot_url` más duplicados;
  y la suma a «Winners cazados» del hub.
- `tirar` → fila en `descartados.md` con el motivo y la permanencia que diga el dueño.
- `re-cazar <fecha>` → agenda del hub. `profundizar` → el nodo vuelve a la cola en modo B.
Las filas decididas bajan al histórico de la bandeja y se anota la tasa de aprobación (`Idea` /
revisadas): < 20 % sube la vara, > 70 % la baja.

**Escritura segura:** nunca reescribir un archivo existente entero; editar con inserciones chicas y agregar
al `log.md` solo al final.
