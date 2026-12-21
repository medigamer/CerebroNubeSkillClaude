# Templates de prompts — versión gpt-image-2.5

Los tipos de página que funcionan, **ya recortados al presupuesto de texto**. Cada template
ya viene dentro de los 450 caracteres literales: si se completa sin agregar bloques, pasa el
medidor.

**Dos reglas de escritura:**

1. El prompt va **en inglés**; el texto que tiene que aparecer dibujado va **entre comillas
   dobles y en el idioma del ebook**. El medidor cuenta justamente lo que está entre comillas.
2. Nunca más de 120 palabras de prompt. Más largo no mejora: diluye.

---

## FORMATO BASE

```
[TIPO DE PÁGINA], [LAYOUT], [CONTENIDO], [FOTO PRINCIPAL], [PALETA],
A4 vertical format 2:3 ratio, professional magazine quality, editorial layout,
large readable typography, generous margins, [MARCA] brand
```

`large readable typography, generous margins` va **siempre**. Es lo que compra legibilidad a
1024x1536.

---

## PÁGINA 1/3 — PRESENTACIÓN

La más segura de las tres: poco texto y una foto grande.

```
Editorial ebook page layout, professional [NICHO] book, [TEMA].
LEFT SIDE (40%): white background, dark [PRINCIPAL] header bar "[MARCA] · [AÑO]",
[ACENTO] badge "[ÍTEM] [NN]", large bold title "[NOMBRE DEL ÍTEM]" in [PRINCIPAL],
description "[UNA LÍNEA, MÁX 60 CARACTERES]",
specs card with icons: "[DATO 1]", "[DATO 2]", "[DATO 3]", "[DATO 4]",
[PRINCIPAL] price box with [ACENTO] text "[PRECIO]".
RIGHT SIDE (60%): full-height professional product photo of [PRODUCTO],
[CONTEXTO/PROPS], soft natural lighting, commercial quality.
A4 vertical 2:3 ratio, magazine quality, large readable typography, generous margins,
[PRINCIPAL] [HEX], [SECUNDARIO] [HEX], [ACENTO] [HEX]
```

**Presupuesto:** 4 datos de ficha, no 5. Descripción de una línea, no de dos o tres.

### Ejemplo — Crochet (mide 212 caracteres)

```
Editorial ebook page layout, professional crochet pattern book, Mundial 2026.
LEFT SIDE (40%): white background, dark navy header bar "LA MUNDIALERA · 2026",
gold badge "PATRÓN 01", large bold title "LLAVERO PELOTA" in dark navy,
description "Pelota tejida en celeste y blanco. 6 cm.",
specs card with icons: "Nivel: Principiante", "Medida: 6 cm", "Hilo: Algodón 4",
"Tiempo: 45 min", navy price box gold text "$4.500".
RIGHT SIDE (60%): full-height professional photo of handmade crochet ball keychain
in light blue and white, metal keyring, white linen, bamboo hooks, natural light.
A4 vertical 2:3 ratio, magazine quality, large readable typography, generous margins,
navy #1A3A6B, sky blue #75AADB, gold #C8973A
```

---

## PÁGINA 2/3 — INSTRUCCIONES

**La página de riesgo.** Es la que más texto acumula: el techo son 6 tarjetas de paso.
Si el ítem necesita 9 pasos, se parte en dos páginas (2/4 y 3/4) y el ítem pasa a tener 4.

```
Editorial ebook page layout, [TIPO] instructions page, clean white background, A4 vertical.
TOP: dark [PRINCIPAL] header "[SECCIÓN] · [ÍTEM NN]".
Small thumbnail photo of the finished [PRODUCTO] top right corner.
LEFT COLUMN: numbered circles list: "[1]", "[2]", "[3]", "[4]", "[5]", "[6]".
RIGHT COLUMN: six step cards alternating [COLOR 1] and [COLOR 2]:
"[PASO 1]", "[PASO 2]", "[PASO 3]", "[PASO 4]", "[PASO 5]", "[PASO 6]".
Bottom [PRINCIPAL] box "[CIERRE]".
Large readable typography, generous margins, [PRINCIPAL] and [ACENTO] scheme
```

**Presupuesto:** 6 materiales de ≤38 caracteres, 6 pasos de ≤60. **La caja de abreviaturas de
se elimina** — era el bloque que más se rompía. Si el nicho la necesita, va en la
página 3/3, donde hay lugar.

### Ejemplo — Repostería (mide 389 caracteres, al filo pero pasa)

```
Editorial ebook recipe page, baking instructions, clean white background, A4 vertical.
TOP: dark bordo header "RECETA 01 · ALFAJOR DE MAICENA".
Small thumbnail photo of finished alfajores top right.
LEFT COLUMN numbered circles: "Manteca 200 g", "Azúcar impalpable 120 g",
"Maicena 300 g", "Harina 100 g", "Yemas 3", "Dulce de leche 400 g".
RIGHT COLUMN six step cards bordo and orange alternating:
"1. Batir manteca y azúcar hasta cremar", "2. Agregar las yemas de a una",
"3. Incorporar harina y maicena tamizadas", "4. Enfriar 30 minutos",
"5. Hornear 160 grados, 12 minutos", "6. Rellenar y rebozar en coco".
Bottom bordo box "No hornear de más: deben quedar blancos".
Large readable typography, generous margins, bordo #8B1A1A, orange #F5A623
```

---

## PÁGINA 3/3 — GRÁFICO + APLICACIONES

Aguanta bien porque el peso está en el dibujo, no en el texto.

```
Editorial ebook page, [TIPO] chart and uses page, A4 vertical, white background.
[ACENTO] header "[SECCIÓN] · [ÍTEM NN]".
LEFT COLUMN: [DIAGRAMA TÉCNICO] showing [QUÉ MUESTRA], labeled numbers,
front and side view. Legend box: "[SÍMBOLO 1]", "[SÍMBOLO 2]", "[SÍMBOLO 3]".
RIGHT COLUMN: three-row table "[TÍTULO]": "[FILA 1]", "[FILA 2]", "[FILA 3]".
Four icon cards: "[USO 1]", "[USO 2]", "[USO 3]", "[USO 4]".
Bottom [PRINCIPAL] price box "[PRECIO] · [MARGEN]".
Large readable typography, generous margins, [PRINCIPAL] [HEX], [ACENTO] [HEX]
```

**Presupuesto:** tabla de 3 filas, no de 5. Leyenda de 3 símbolos, no de 6.

---

## PORTADA

Pocas cadenas y grandes: es la página que mejor sale de todas.

```
Professional ebook cover design, [NICHO] themed.
Dark [PRINCIPAL] background with subtle [TEXTURA] pattern and decorative circles.
TOP: [ACENTO] small text "[MARCA] PRESENTA".
CENTER: huge bold title "[LÍNEA 1]" in white, "[LÍNEA 2]" in [SECUNDARIO],
subtitle "[SUBTÍTULO]" in white, decorative [ACENTO] horizontal line,
[ACENTO] badge "[EDICIÓN]".
Three stat badges: "[N1] [LABEL 1]", "[N2] [LABEL 2]", "[N3] [LABEL 3]".
Bottom small muted text "[MARCA] · [AÑO]".
A4 vertical 2:3 ratio, premium editorial design, large readable typography,
[PRINCIPAL] [HEX], [SECUNDARIO] [HEX], [ACENTO] [HEX]
```

**Se eliminó**: la caja de 5 bullets de contenido y la caja de frase
motivacional. Eran 8 cadenas más y es donde se deformaba el título, que es lo único que importa
en una portada.

---

## ÍNDICE

```
Professional ebook table of contents page, [NICHO] themed, A4 vertical, white background.
Dark [PRINCIPAL] header "[TÍTULO ÍNDICE]".
Centered list with [ACENTO] numbered circles, one line each:
"[ENTRADA 1]", "[ENTRADA 2]", "[ENTRADA 3]", "[ENTRADA 4]", "[ENTRADA 5]",
"[ENTRADA 6]", "[ENTRADA 7]", "[ENTRADA 8]".
Bottom [ACENTO] line and small text "[MARCA]".
A4 vertical 2:3, large readable typography, generous margins, [PRINCIPAL] [HEX], [ACENTO] [HEX]
```

**Máximo 8 entradas por página de índice.** Si el ebook tiene más, va un segundo índice. Es la
página que más se rompe si se apila: entradas cortas, de ≤34 caracteres.

---

## BIENVENIDA

```
Professional ebook welcome page, [NICHO] themed, A4 vertical, warm [FONDO] background.
[ACENTO] decorative ornament at top.
Large serif headline "[TITULAR DE BIENVENIDA]" in [PRINCIPAL].
Below, three short paragraphs of body text in dark grey, comfortable line spacing:
"[PÁRRAFO 1]", "[PÁRRAFO 2]", "[PÁRRAFO 3]".
Bottom handwritten-style signature "[FIRMA]".
A4 vertical 2:3, editorial book design, large readable typography, generous margins,
[PRINCIPAL] [HEX], [ACENTO] [HEX]
```

**Los tres párrafos son de ≤110 caracteres cada uno.** Es el único lugar de todo el ebook con
texto corrido, y aun así corto. Si hace falta una bienvenida larga de verdad, esa página se
maqueta en HTML y se inserta en el PDF.

---

## SEPARADOR DE CATEGORÍA

La más segura de todas: casi no tiene texto.

```
Professional ebook category divider page, [NICHO] themed, full bleed.
Solid [COLOR CATEGORÍA] background with decorative circles in a darker shade.
Top and bottom alternating [SECUNDARIO] and white horizontal stripes.
Centered: small caps "[MARCA] · [AÑO]", giant decorative letter "[LETRA]" in [ACENTO],
large serif "[NOMBRE DE CATEGORÍA]" in white, "[N] [TIPO DE ÍTEMS]" in [SECUNDARIO].
Bottom [ACENTO] badge "[RANGO DE PRECIOS]".
A4 vertical 2:3, large readable typography, [CATEGORÍA] [HEX], [ACENTO] [HEX], white
```

**Se eliminó** la lista de ítems de la categoría: eran 6-8 cadenas más en
una página cuyo trabajo es respirar.

---

## SISTEMA DE NEGOCIO

```
Professional ebook business page, [NICHO] themed, A4 vertical, white background.
Dark [PRINCIPAL] header "[TÍTULO DE LA SECCIÓN]".
Three scenario cards side by side with [ACENTO] icons:
"[ESCENARIO 1]", "[ESCENARIO 2]", "[ESCENARIO 3]",
each with a large number "[CIFRA 1]", "[CIFRA 2]", "[CIFRA 3]".
Bottom [PRINCIPAL] box "[CONCLUSIÓN]".
A4 vertical 2:3, magazine infographic style, large readable typography, generous margins,
[PRINCIPAL] [HEX], [ACENTO] [HEX]
```

---

## CIERRE

```
Professional ebook closing page, [NICHO] themed, A4 vertical, [PRINCIPAL] background.
Centered [ACENTO] ornament.
Large serif headline "[TITULAR DE CIERRE]" in white.
Two short lines "[LÍNEA 1]", "[LÍNEA 2]".
[ACENTO] button-shaped box "[LLAMADO A LA ACCIÓN]".
Bottom small text "[MARCA] · [CONTACTO]".
A4 vertical 2:3, premium editorial design, large readable typography,
[PRINCIPAL] [HEX], [ACENTO] [HEX]
```

---

## Trucos que sí mueven la aguja a 1024x1536

- **`large readable typography, generous margins`** en todas. Es lo que evita que el modelo
  apile texto chico.
- **Números cortos.** `"45 min"` sale siempre bien; `"45-60 minutos aproximadamente"` no.
- **Una idea por cadena.** Dos frases dentro de la misma comilla es donde aparece la palabra
  mutilada.
- **Nunca pedir texto en vertical, curvo ni sobre foto con mucho detalle.** Sobre foto va solo
  título grande, y siempre con caja de color detrás.
- **El número de ítem va en el prompt** (`"PATRÓN 01"`) para poder rastrear qué página es cuál
  cuando hay 100.
- Si una página sale mal dos veces seguidas, **no es el prompt: es el presupuesto**. Recortar.
