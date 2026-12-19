# Dirección de arte — Fase 3 del Modelador Supremo

Por qué las páginas salían todas iguales, y el procedimiento para que no.

---

## 1. El diagnóstico

Cuando a un modelo se le pide «una landing linda» sin más, entrega **el promedio de todo lo que
vio**. Y el promedio de las landings de infoproductos que existen en internet es siempre la misma
página. No es falta de talento: es que sin una restricción que lo obligue a elegir, promediar es
literalmente lo óptimo.

Tres cosas producían el problema, y las tres son estructurales:

1. **El CSS se pedía primero.** El prompt viejo arrancaba por «PASO 1 — CSS», antes de que
   existiera la oferta. Una paleta decidida antes que la big idea no puede derivar de nada.
2. **No había concepto rector.** Sin una frase que diga *qué es* esta marca, cada sección se
   resuelve por separado, y cada decisión suelta cae al default.
3. **No había nada prohibido.** Un brandbook que solo dice qué sí, no aparta de nada.

---

## 2. El antipatrón, con nombre y apellido

Esto es el default. Si la página que sale se parece a esto, salió mal, aunque esté prolija:

| Elemento | El default que hay que evitar |
|---|---|
| **Fondo** | Blanco puro, con una sección de degradado violeta→azul o teal→verde |
| **Tarjetas** | Blancas, `border-radius: 16px`, sombra suave difusa, borde gris 1px |
| **Tipografía** | Inter o Poppins para todo, títulos en 700, cuerpo en 400 |
| **Íconos** | Lineales de dos tonos, redondeados, uno por beneficio — o peor, emojis |
| **Acento** | Un solo azul/verde saturado repartido parejo por toda la página |
| **Badges** | Píldoras de fondo pastel con texto del mismo color más oscuro |
| **Ritmo** | Todas las secciones con el mismo padding y el mismo ancho de columna |
| **Fotos** | Mockups flotando sobre un degradado, con sombra y reflejo |

**La regla operativa:** si un elemento se puede describir sin nombrar el producto, es default.
Una tarjeta blanca redondeada con ícono lineal describe *cualquier* infoproducto. Una pieza de
cerámica sobre fondo marrón tostado con un solo detalle en terracota describe **ese** producto.

**Y el corolario incómodo:** Inter, el degradado y el `border-radius: 16px` no están prohibidos
en sí mismos. Están prohibidos **como default**. Si un territorio los elige por una razón que se
puede escribir, entran.

---

### 2 bis. Los defaults de la IA y las fuentes gastadas

Además del default «SaaS» de la tabla, los modelos caen en **tres estéticas** sea cual sea el
producto. Son legítimas si el territorio las pide por una razón escrita; si el territorio quedó
libre y aterrizó en una, el chequeo falló:

1. **Crema + serif display de alto contraste + acento terracota o rojo señal.** Es el default
   del modelo para todo lo cálido, familiar, de libros o de chicos. Tratá esa primera paleta
   como **ya gastada** y rehacela desde los materiales saturados del mundo del producto (tela
   de encuadernación, hilo, sobrecubierta), no desde el papel.
2. **Casi negro + un solo neón + bordes que brillan.**
3. **Editorial de diario:** filetes finos, serif itálica de display y etiquetas chicas en
   monoespaciada con tracking.

**El test:** si alguien puede adivinar la estética sabiendo solo la categoría —o la categoría
más «de qué se aparta»—, hay que rehacerla.

**Fuentes gastadas** (el promedio del entrenamiento; usarlas exige una razón que ninguna otra
fuente cumpla, y «el tema lo pide» no es razón): Fraunces, Playfair Display, Cormorant, Lora,
Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter como display, DM Sans,
DM Serif, Outfit, Plus Jakarta Sans, Instrument Sans. Las asociaciones «libro → serif»,
«artesanal → manuscrita», «tech → mono» son justo las que esta lista corta.

> Esto vale **solo cuando hay que inventar el territorio**. Si se modela un competidor que tiene
> un sistema visual propio, el territorio es el suyo aunque caiga en una de estas tres (ver la
> nota de la Fase 3 del SKILL).

---

## 3. De dónde sale un territorio

No del gusto, ni de la moda, ni de la categoría. De **cuatro insumos que ya están escritos** al
llegar a esta fase:

| Insumo | De dónde | Qué aporta |
|---|---|---|
| **Big idea** | §4 del core offer | El concepto rector |
| **Villano** | §2 y §6 del core offer | De qué hay que apartarse visualmente |
| **Mercado** | La Fase 0 | Códigos locales, densidad, formalidad |
| **Categoría del producto** | §1 | El objeto que el mockup tiene que parecer |

**El villano es el insumo más útil y el que nadie usa.** Si el villano es «la información
desordenada de los foros», el territorio tiene que **verse ordenado** — retículas duras, tablas,
numeración visible. Si el villano es «la solemnidad de los manuales médicos», el territorio tiene
que verse cálido y humano. La estética discute con el villano.

### El ejemplo que funcionó

Del brandbook de un curso ficticio de cerámica:

> **Concepto rector:** *taller de cerámica*. Cálido, mate, táctil y ordenado. **Nada de estética
> spa, nada de estética «Pinterest pastel», nada de estética «lujo dorado».** La referencia mental
> es una mesa de taller con piezas recién salidas del horno: honesta, con un solo color fuerte a la vez.

Cuatro movimientos en un párrafo: **nombra** el territorio, lo **adjetiva** (4 adjetivos, no 12),
declara **tres cosas de las que se aparta**, y da una **referencia mental física** — un objeto
real, no una vibra. De ahí salió sin ambigüedad que el fondo fuera `#2B211C` (nunca negro puro:
siempre con una insinuación de marrón) y que el terracota apareciera **una sola vez por pieza**.

Esa última decisión es la que hace la diferencia entre un brandbook y una paleta: **la escasez
declarada**. «El terracota es escaso a propósito: es lo que dirige la mirada.»

---

## 4. El procedimiento

### 4.1. Escribir tres territorios candidatos

Tres, no uno — porque el primero que sale suele ser el más obvio de la categoría (salud → azul
clínico; finanzas → verde y negro; maternidad → beige y terracota). El tercero es el que suele
ganar.

**Antes de los tres, siete.** En borrador, sin mostrárselos al usuario:

1. Anotá **el rut**: la página que esta categoría siempre publica y su opuesto predecible. Los
   dos quedan fuera de la lista. Si el nombre del producto ya pinta una imagen literal (una
   «brújula», un «cuaderno»), esa lectura literal ocupa **como mucho un** candidato.
2. Listá **siete sistemas visuales concretos** que el avatar conoce de memoria: objetos,
   lugares, rituales, y también sus tradiciones gráficas (la notación, las publicaciones, los
   formularios y las pantallas que lee todos los días). Una línea cada uno: por qué resuena y
   cómo carga el mecanismo. Pregunta guía: *¿cómo se veía este mundo antes de internet?*
3. **Chequeo de familias:** si más de tres de los siete son del mismo material (todo papel, todo
   arcilla), la búsqueda se quedó en el objeto más obvio; seguí hasta cubrir **al menos
   tres familias**.
4. De esos siete salen los tres territorios, ordenados por resonancia con el avatar.

> ⚠️ El ejemplo de abajo («Cuaderno de campo»: crema, tinta sepia, serif) es justamente el
> default n.º 1 de §2 bis. Sirve como formato de las cinco líneas, no como dirección a imitar.

Cada candidato ocupa **cinco líneas y ni una más**:

```markdown
### Territorio B — «Cuaderno de campo»
**Concepto rector:** el cuaderno de un botánico que anota lo que observa. Papel, tinta y prensa.
**Se aparta de:** la estética wellness de spa · el verde saturado de "natural" · el minimalismo blanco.
**Referencia mental:** una lámina botánica del XIX pegada en un cuaderno de tapa dura.
**Cómo suena la página:** crema y tinta sepia, tipografía con serif en los títulos, ilustración
lineal en vez de foto, una anotación manuscrita por sección.
**Discute con el villano** («los consejos sueltos de Instagram») mostrando registro y método.
```

**Los tres tienen que ser genuinamente distintos.** Tres paletas del mismo concepto no son tres
territorios. Si los tres se pueden describir con la misma frase, hay que volver.

### 4.2. El usuario elige uno — viendo los tres

Es el Gate 3. Puede elegir uno, pedir un cuarto, o mezclar dos — pero **sale con uno solo**.

**Se elige mirando, no leyendo.** Si la sesión tiene un tool para mostrar widgets (`show_widget`
o un artifact HTML), presentá los tres territorios así; si no, escribí un `territorios.html` en
la carpeta del producto y pedile al usuario que lo abra:

- **Tres tarjetas en grilla** (`repeat(auto-fit, minmax(200px, 1fr))`), una por territorio.
- En cada tarjeta, de arriba abajo:
  1. Letra + nombre del territorio. La recomendada lleva borde de acento de 2px y una etiqueta
     «recomendado».
  2. **Fila de 5 muestras de color**: fondo · fondo alterno · acento principal · acento escaso ·
     texto — los hex exactos que después van al BRANDING.
  3. **Recuadro de vista previa pintado con el fondo del territorio**: una etiqueta chica en
     versalitas y un **titular del propio producto** —de la big idea o del hook— escrito con
     **las fuentes reales** del territorio (link de Google Fonts al principio) y el acento
     escaso usado una sola vez. Si el territorio tiene un motivo gráfico (barras, sello,
     resaltador), dibujalo en miniatura acá.
  4. Dos líneas de cómo se ve la página (fotos, textura, dónde aparece el acento escaso).
  5. Si es un widget, un botón `Elijo X ↗` que mande la elección al chat.
- **Debajo, en el chat:** la tabla de una fila por territorio (concepto rector · se aparta de ·
  referencia mental · cómo discute con el villano) y la recomendación en una línea. El texto no
  se repite dentro de las tarjetas.

### 4.3. Traducir el territorio a seis decisiones concretas

Un territorio no es utilizable hasta que fija esto. Cada decisión se escribe con su *por qué*:

1. **Paleta.** Fondo · fondo alterno · superficie de tarjeta · borde · **un** acento principal ·
   **un** acento de valor **escaso** · texto títulos · texto cuerpo · texto etiqueta · rojo de
   advertencia. Y la regla de traducción entre modo claro y oscuro: **el acento no cambia; lo
   que se invierte es el fondo y el texto.**
2. **Tipografía.** Familia de títulos · familia de cuerpo · **nunca más de dos** · el tratamiento
   de las etiquetas (mayúsculas, tamaño chico, `letter-spacing` 0.08–0.11em) · cómo se ven los
   números y datos destacados.
3. **El motivo de marca.** Un elemento gráfico que se repite y sella el producto — la huella
   del torno en el curso de cerámica, una retícula, un sello, una silueta. Aparece en relieve en las tapas,
   como marca de agua tenue en los fondos, y como emblema en círculo.
4. **El tratamiento de tarjeta.** Radio, borde, sombra o no, y **si la superficie es más clara o
   más oscura que el fondo** (en ese producto: siempre un escalón más clara, nunca al revés).
5. **El ritmo de la página.** Qué secciones van en claro y cuáles en oscuro, y por qué. La
   alternancia es lo que le da estructura a un scroll largo — y la sección de oferta casi siempre
   quiere ir en el modo opuesto al resto.
6. **Los prompts base de imágenes** — dos recetas distintas: una para **mockups** (objetos
   físicos fotografiados) y otra para **pantallas del producto** (screenshots planos). Se escriben
   completos, para copiar y pegar cambiando solo la descripción de la pieza.

---

## 5. La salida: `<Producto> BRANDING.txt`

Siete secciones, molde del catálogo:

```
# Brandbook y Guía de Estilo Visual
    Producto · Mercado · Objetivo · Concepto rector (el párrafo de cuatro movimientos)
## 1. Paleta de Colores       base · acentos · texto · señalización · paleta clara de landing
## 2. Tipografía              familias · etiquetas · números · jerarquía de una página
## 3. Elementos Gráficos e Iconografía    el motivo de marca · íconos · reglas · sellos
## 4. Estructura y Composición de Página  4:5 del vistazo · mockups · formatos y sus usos
## 5. Tono de Comunicación
## 6. Prompt Base para Generación de Imágenes    mockups · pantallas
## 7. Aplicación Rápida — Referencia de un Vistazo
```

**Cada color lleva su uso escrito al lado.** `#B4780B — un solo elemento por pieza: el número
clave, la cifra de ahorro, el lazo de regalo. Nunca para texto corrido.` Un hex sin uso es una
paleta; un hex con uso es una instrucción.

---

## 6. Dónde se aplica lo que se decidió acá

El brandbook no es un documento decorativo: es la fuente de cinco piezas posteriores. Si algo
más adelante contradice al brandbook, **manda el brandbook** — o se cambia el brandbook y se
propaga.

| Pieza | Qué toma |
|---|---|
| CSS de la landing (Fase 4) | Paleta clara + tipografía + tratamiento de tarjeta + ritmo |
| Mockups (Fase 5) | El prompt base de objetos |
| Vistazo de producto (Fase 5) | El prompt base de pantallas + el formato 4:5 |
| Banner del checkout (Fase 5) | Paleta + motivo de marca |
| PDF de bienvenida (Fase 6) | `estilo.css` deriva de acá |

Y más adelante, fuera de este skill: los entregables (el método de entregables) y el documento
maestro (el documento maestro), que se construye **con la identidad visual del propio
producto** porque el comprador abre el mapa de acceso y el manual uno detrás del otro.

---

## 7. La sección firma

El territorio resuelve la piel. La **sección firma** resuelve la memoria.

Es **una sola** sección de la landing, exclusiva de este producto, que nace del mecanismo único:
la tabla que solo este producto puede mostrar, el diagrama del método, el antes/después del
villano, la calculadora embebida. Va donde el mecanismo se explica — normalmente entre «solución»
y «3 pasos».

**Es el único lugar donde la estructura validada admite algo nuevo**, y por eso tiene que ganárselo:
si la sección firma se puede sacar sin que la página pierda nada, no era una sección firma, era
decoración. La prueba: ¿alguien podría describirle esta página a otra persona nombrando esa
sección? Si no, hay que buscar otra.

---

## Checklist del Gate 3

- [ ] Los tres territorios son genuinamente distintos, no tres paletas del mismo concepto
- [ ] Cada uno declara **de qué se aparta** y una referencia mental **física**
- [ ] El elegido discute con el **villano** del core offer, no solo con la categoría
- [ ] Ninguna decisión coincide con la tabla del antipatrón sin una razón escrita
- [ ] Hay **un** acento de valor y está declarado como **escaso**
- [ ] Cada hex lleva su uso al lado
- [ ] Los dos prompts base están escritos completos, listos para copiar
- [ ] La sección firma nace del mecanismo único y no se puede sacar sin pérdida
