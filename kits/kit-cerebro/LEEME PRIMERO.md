# LEEME PRIMERO — Instalá tu segundo cerebro

Este kit instala un **segundo cerebro** para tu negocio de infoproductos: una carpeta
de archivos de texto que Claude escribe y lee, donde vive TODO el conocimiento de tus
productos — ofertas, avatares, ángulos, anuncios, traducciones.

## Requisitos (antes de empezar)

1. **Claude Code** instalado y logueado, con plan **Pro como mínimo**.
   (Cómo instalarlo: buscá «instalar Claude Code» en YouTube o entrá a
   https://docs.anthropic.com/claude-code — no es parte de esta clase.)
2. **Obsidian** instalado (gratis): https://obsidian.md/download

## Instalación (5 minutos)

### Paso 1 — Descomprimí el kit donde va a vivir tu negocio

Descomprimí `kit-cerebro.zip` donde quieras tener tu negocio (ej. `D:\` en Windows,
tu carpeta de usuario en Mac). Te queda una carpeta **`Mi Negocio`** lista — renombrala
como quieras (ej. el nombre de tu marca).

### Paso 2 — Verificá la estructura

Adentro tienen que estar las dos carpetas HERMANAS, una al lado de la otra:

```
Mi Negocio\
├── Cerebro\        ← el cerebro (CLAUDE.md, wiki, index, log)
└── Productos\      ← tus productos (fuente). Trae la plantilla y un ejemplo.
```

⚠️ Importante: `Cerebro` y `Productos` van al mismo nivel. El cerebro busca los
productos en la carpeta hermana `..\Productos\`.

### Paso 3 — Abrí el cerebro con Claude Code

Abrí la terminal **parado dentro de la carpeta Cerebro**:

- **Windows:** abrí la carpeta `Cerebro` en el Explorador → clic en la barra de
  dirección → escribí `cmd` y Enter → en la ventana negra escribí `claude` y Enter.
- **Mac:** abrí Terminal → escribí `cd ` (con espacio), arrastrá la carpeta `Cerebro`
  a la ventana, Enter → escribí `claude` y Enter.

Claude va a leer solo el `CLAUDE.md` (el manual del cerebro — ya viene escrito, no
hace falta tocarlo). Probá que funciona preguntándole:

```
¿qué productos hay en el cerebro?
```

Debería contestarte hablando de **Huerta en Casa**, el producto de ejemplo.

### Paso 4 — Vinculá el cerebro con Obsidian

Obsidian es el visor del cerebro: ahí navegás las páginas, los links y el grafo.

1. Abrí Obsidian → **Open folder as vault** (Abrir carpeta como bóveda).
2. Elegí la carpeta `Cerebro`.
3. Si pregunta si confiás en la bóveda: sí.
4. Abrí `index.md` → clic en `[[huerta-en-casa]]` → estás navegando tu cerebro.
5. Apretá el ícono del **grafo** (o Ctrl/Cmd+G) para ver el mapa de conexiones.

### Paso 5 — Tu primera misión

Abrí el archivo **PRIMEROS PASOS.md** de este kit y hacé la misión del Día 1 (hoy):
tu primera ingesta, con el producto de ejemplo. Son 10 minutos.

## Qué trae el kit

| Qué | Para qué |
|---|---|
| `Cerebro\CLAUDE.md` | El manual del bibliotecario. Claude lo lee solo en cada sesión. |
| `Cerebro\index.md` | El catálogo de todo lo que hay. |
| `Cerebro\log.md` | La bitácora: todo lo que se hace queda registrado. |
| `Cerebro\RAW\` | Bandeja de entrada para material suelto. |
| `Cerebro\wiki\` | Donde Claude escribe el conocimiento. Trae un producto de ejemplo. |
| `Productos\_PLANTILLA PRODUCTO\` | Copiala por cada producto nuevo tuyo. |
| `Productos\HUERTA EN CASA\` | Carpeta fuente del ejemplo — para practicar tu primera ingesta. |
| `PRIMEROS PASOS.md` | Tu misión de los primeros 7 días. |

## Las 3 órdenes que vas a usar todos los días

| Vos decís | El cerebro hace |
|---|---|
| «ingerí el producto X» | Lee la carpeta fuente y escribe la ficha en la wiki. |
| cualquier pregunta del negocio | Contesta citando las páginas del cerebro. |
| «corré un lint» | Se audita: contradicciones, huecos, páginas sueltas. |

Eso es todo. El resto lo hace el manual.
