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
Una tarjeta blanca redondeada con ícono lineal describe *cualquier* infoproducto. Una ficha de
laboratorio sobre fondo verde carbón con un solo número en dorado describe **ese** producto.

**Y el corolario incómodo:** Inter, el degradado y el `border-radius: 16px` no están prohibidos
en sí mismos. Están prohibidos **como default**. Si un territorio los elige por una razón que se
puede escribir, entran.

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

Del brandbook de un producto de laboratorio del catálogo de origen:

> **Concepto rector:** *laboratorio premium*. Oscuro, clínico, caro y calmo. **Nada de estética
> fitness, nada de estética farmacia, nada de estética "biohacker neón".** La referencia mental
> es un instrumento científico bien diseñado: preciso, sobrio, con un solo dato brillando a la vez.

Cuatro movimientos en un párrafo: **nombra** el territorio, lo **adjetiva** (4 adjetivos, no 12),
declara **tres cosas de las que se aparta**, y da una **referencia mental física** — un objeto
real, no una vibra. De ahí salió sin ambigüedad que el fondo fuera `#0B1F1C` (nunca negro puro:
siempre con una insinuación de verde) y que el dorado apareciera **una sola vez por pieza**.

Esa última decisión es la que hace la diferencia entre un brandbook y una paleta: **la escasez
declarada**. «El dorado es escaso a propósito: es lo que dirige la mirada.»

---

## 4. El procedimiento

### 4.1. Escribir tres territorios candidatos

Tres, no uno — porque el primero que sale suele ser el más obvio de la categoría (salud → azul
clínico; finanzas → verde y negro; maternidad → beige y terracota). El tercero es el que suele
ganar.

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

### 4.2. El usuario elige uno

Es el Gate 3. Puede elegir uno, pedir un cuarto, o mezclar dos — pero **sale con uno solo**.

### 4.3. Traducir el territorio a seis decisiones concretas

Un territorio no es utilizable hasta que fija esto. Cada decisión se escribe con su *por qué*:

1. **Paleta.** Fondo · fondo alterno · superficie de tarjeta · borde · **un** acento principal ·
   **un** acento de valor **escaso** · texto títulos · texto cuerpo · texto etiqueta · rojo de
   advertencia. Y la regla de traducción entre modo claro y oscuro: **el acento no cambia; lo
   que se invierte es el fondo y el texto.**
2. **Tipografía.** Familia de títulos · familia de cuerpo · **nunca más de dos** · el tratamiento
   de las etiquetas (mayúsculas, tamaño chico, `letter-spacing` 0.08–0.11em) · cómo se ven los
   números y datos destacados.
3. **El motivo de marca.** Un elemento gráfico que se repite y sella el producto — la cadena
   molecular del producto de laboratorio, una retícula, un sello, una silueta. Aparece en relieve en las tapas,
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
