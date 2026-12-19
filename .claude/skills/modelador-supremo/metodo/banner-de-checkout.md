# Banner de checkout — metodología

> **Para qué sirve.** El banner es lo primero que ve el comprador cuando llega a la página de pago.
> Si se ve improvisado, la compra se enfría en el último paso. Este documento explica cómo hacerlo
> bien con un generador de imágenes por IA, en cualquier idioma y para cualquier plataforma de cobro
> que acepte una imagen arriba del formulario.

**Costo típico:** 2 a 4 imágenes generadas, tope 6. Probado con gpt-image-2 por API (≈ USD 0,01 por
imagen; banner completo USD 0,02-0,06). Sirve cualquier generador que acepte 2-3 imágenes de
referencia, tamaño libre y texto legible. **Tiempo:** 10 a 15 minutos.

---

## 0. Las reglas que no se negocian

1. **Lo hace un generador de imágenes, no HTML ni un editor de plantillas.** El banner es foto,
   volumen y producto físico. Armado con tarjetas planas e íconos se ve como un montaje barato.
   (El boceto de layout del caso B sí puede hacerse en cualquier editor: es solo referencia, no el banner.)
2. **Colores, tono de foto y prohibiciones salen del manual de marca del producto**, nunca del molde
   que se usa como referencia.
3. **Si el producto tiene una experta o vocera, aparece con LA MISMA CARA que en la landing.** Su
   foto va como imagen de referencia. No vale una persona parecida. Si no hay experta: una persona
   del público objetivo usando el producto. Con la foto de una persona real hace falta su permiso,
   y no todos los generadores mantienen la cara.
4. **Los entregables se ven como objetos físicos con contenido visible**: una carpeta con
   separadores, un mazo de fichas con dibujos, una lámina con filas escritas. Nunca hojas en blanco
   ni tarjetas con un ícono.
5. **Todo el texto va en el idioma del mercado**, dictado zona por zona, exacto, con sus tildes y
   diacríticas.
6. **El texto nunca se corrige con parches locales** (pegar un recuadro encima, retocar letras con
   un editor). Se nota. Se corrige con otra pasada del generador o se genera de nuevo.
7. **Medida final: 1738 × 905 px** (1,92:1), reescalando la imagen entera, nunca recortándola. Es
   la medida con la que se probó el método; si tu plataforma pide otra, manda la suya (y generá en
   una proporción cercana a esa).
8. **Cada palabra se revisa antes de publicar.** Es la pieza con más texto de todo el lanzamiento y
   donde el generador más se equivoca.

---

## 1. Elegir el caso

| Caso | Referencia principal | Otras referencias | Qué se le pide al generador |
|---|---|---|---|
| **A · Traducción** (el producto ya tiene un banner bueno en otro idioma) | El banner vigente del idioma de origen | Tapas o mockups ya traducidos al idioma nuevo | Reproducir la referencia idéntica; el único cambio es que todo el texto está traducido |
| **B · Producto nuevo** (o el banner anterior es malo) | Una maqueta de layout: un banner propio que ya funcionó, o un boceto simple con las 5 zonas del punto 3 | Foto de la experta + mockup o tapas del producto | El layout de la maqueta con los colores de la marca |

- **Caso A:** se usa el banner que está **publicado hoy**, no un archivo viejo de la carpeta. Si no
  lo tenés en disco, bajalo del checkout en vivo y verificá que mida lo mismo que el original
  (1738 × 905), no la miniatura reducida que sirve la página. La experta ya está en ese banner: no
  hace falta pasar su foto.
- **Caso A:** nunca pidas «más simple» o «con menos texto». El banner traducido tiene que decir lo
  mismo que el original.
- **Caso B sin maqueta:** el primer banner se arma solo con la descripción zona por zona del punto 3.
  En el molde del caso B, borrá el párrafo «REFERENCE IMAGE 1 is the LAYOUT…» y la frase «they
  replace the colours of the template»; la experta pasa a ser la referencia 1 y los objetos la 2.
  Cuando salga uno bueno, ese pasa a ser la maqueta de todos los siguientes.

En este documento, **maqueta** es la imagen de layout que va como referencia y **molde** es el texto
del prompt para completar.

---

## 2. Insumos (se juntan ANTES de generar)

- **Manual de marca:** códigos hex y tono de la fotografía. El molde usa estos:
  HEX 1 = fondo oscuro de la marca · HEX 2 = segundo tono del degradado · HEX 3 = borde, más claro ·
  HEX 4 = relleno del panel · HEX 5 = acento de los checks · TEXT HEX = texto (claro) ·
  VALUE ACCENT HEX = «acento de valor», el color reservado para el resaltador del precio ·
  fondo exterior = casi negro.
- **Oferta:** promesa en 2 líneas, lista de «lo que incluye» (4 o 5 ítems), precio, precio de ancla
  (el «valor total» tachado) y días de garantía.
- **Foto de la experta** (si hay), la misma que usa la landing.
- **Mockups o tapas en el idioma del mercado**, con los títulos exactos que ya están publicados.
- **Precio y moneda del país.** Si el banner muestra el precio, hace falta un banner por moneda.

---

## 3. El layout, zona por zona (caso B)

Una tarjeta de esquinas redondeadas con degradado diagonal y un borde fino más claro. Tipografía
sin serifa geométrica (tipo Poppins), texto claro. Por fuera de la tarjeta, un fondo casi negro y plano.
Los textos entre comillas de abajo son ejemplos: se adaptan al idioma y al registro del mercado.

1. **Arriba, centrado:** la promesa en 2 líneas, con las palabras clave en negrita.
2. **Mitad izquierda:** la experta (o una persona del público) de medio cuerpo, mirando a cámara,
   sosteniendo el producto con contenido visible; los mockups apoyados al lado.
3. **Mitad derecha:** un panel translúcido con 4 o 5 líneas, cada una con un check dentro de un
   círculo: entregable principal, piezas clave, bonos, acceso de por vida y garantía.
4. **Abajo a la izquierda:** «Valor total» con el ancla tachada · «Sumate HOY por solo:» · el
   **precio en grande** sobre un resaltador del acento de valor. Es el único elemento de ese color
   en todo el banner.
5. **Abajo a la derecha:** «Sumate a **<Producto>** con un descuento **ESPECIAL HOY**».

El degradado y la tipografía son de la maqueta; los **colores** son siempre los de la marca.

---

## 4. Escribir el prompt

**Orden del prompt:**

1. Formato de la imagen.
2. Qué es cada imagen de referencia.
3. Colores, con su hex.
4. Texto zona por zona, entre comillas.
5. Las prohibiciones.

**Reglas al escribirlo:**

- **Guardalo en un archivo de texto UTF-8.** Si se pega por una consola que rompe las tildes, el
  generador imprime el error tal cual.
- **Nombrá en el prompt las letras difíciles del idioma** (por ejemplo `ő` y `ű` en húngaro,
  `ă ș ț` en rumano, las mayúsculas con háček en checo). Van en el prompt inicial, no recién en la
  corrección.
- **Si la referencia está en otro idioma:** «copy the photo and the layout, NONE of its words».
- **Tapas con pocas palabras grandes** (nombre y subtítulo corto) salen bien. Un subtítulo largo en
  una tapa chica sale revuelto.

### Molde de prompt (caso B)

(En esta skill el mismo molde, listo para completar, está en `plantillas/prompts/banner_checkout.txt`,
y las referencias se pasan con `--ref` de `scripts/imagenes/generar.py`.)

Reemplazá lo que está entre corchetes. El prompt va en inglés; los textos del banner, en el idioma
del mercado.

```text
IMAGE FORMAT: wide landscape checkout banner, 1792x928.

REFERENCE IMAGE 1 is the LAYOUT AND STYLE TEMPLATE: a rounded card with a diagonal gradient, a 2px
lighter border, a geometric sans font (Poppins-like), light text, a translucent rounded panel on the right with a
checklist of check-circle icons, and a price block at the bottom. Reproduce EXACTLY this
composition, proportions, gradient direction, rounded corners, font style and hierarchy. Only the
COLOURS, the texts, the person and the product objects change.

BRAND COLOURS (from the product brandbook, they replace the colours of the template): the card
gradient goes from [HEX 1] at the top-left to [HEX 2] at the bottom-right; the card border and the
right panel border are [HEX 3]; the right panel fill is a semi-transparent [HEX 4]; the check-circle
icons are [HEX 5] with a white check; the big price "[PRICE]" is written in [HEX 1] on a [VALUE
ACCENT HEX] rounded highlighter (the ONLY element of that colour); the struck-through anchor is
light grey; all other text is [TEXT HEX]. [Brand prohibitions: no gold, no glow, etc.]

REFERENCE IMAGE 2 is [NAME], the expert of this product. [She/He] must appear in the banner with the
SAME FACE, same hair, same age, same clothes, same expression. Not a similar person: the same person.
[WITHOUT AN EXPERT, replace this paragraph with: "No reference person: a [age, gender, look] person
from the target audience, half-body, holding the product." and renumber the next reference as 2.]

REFERENCE IMAGE 3 shows the product objects: [describe them]. Reuse these exact objects as the
product mockups.

LAYOUT, zone by zone (all text exact, in [LANGUAGE] — do not translate, do not add words, no word in any
other language; mind these letters: [difficult letters of the language]):

1. TOP, centred, two lines, large, key words in bold: "[PROMISE LINE 1]" / "[PROMISE LINE 2]"
   (bold: "[words]").

2. LEFT HALF, below the headline: a photographic composition. [NAME], half-body, smiling at the
   camera, holding [the product with visible content]. Beside [her/him], [the mockups]. Soft studio
   light, the gradient as background, slight depth, no clutter.

3. RIGHT HALF: a rounded panel with a thin lighter border and semi-transparent fill, containing
   five lines, each preceded by a check-circle icon:
   "[ITEM 1]"
   "[ITEM 2]"
   "[ITEM 3]"
   "[BONUSES]"
   "[LIFETIME ACCESS AND N-DAY GUARANTEE]"

4. BOTTOM LEFT, under the photo: small text "[Total value]" followed by the struck-through
   "[ANCHOR]"; below it, bold "[Join TODAY for only:]"; below it, very large bold "[PRICE]" on the
   value-accent highlighter.

5. BOTTOM RIGHT, under the panel, two lines, centred: "[Join PRODUCT with a]" / "[SPECIAL discount
   TODAY]".

Everything inside the rounded card; outside the card the background is near-black [HEX], flat, no
glow. Crisp, legible text, no spelling changes, no extra words, no watermark.
```

### Molde de prompt (caso A, traducción)

```text
IMAGE FORMAT: wide landscape checkout banner, 1792x928.

REFERENCE IMAGE 1 is the finished banner. Reproduce it PIXEL-FOR-PIXEL IDENTICAL: same composition,
same person with the same face, same objects, same colours, same typography. The ONLY change: every
piece of text is translated into [LANGUAGE]. Copy NONE of the words of the reference.

REFERENCE IMAGE 2 shows the product covers already translated: use these exact titles on the objects.

Texts, zone by zone, exact (mind these letters: [difficult letters]):
1. TOP: "[...]" / "[...]"
2. RIGHT PANEL: "[...]", "[...]", "[...]", "[...]", "[...]"
3. BOTTOM LEFT: "[...]" + struck-through "[ANCHOR]"; "[...]"; "[PRICE]"
4. BOTTOM RIGHT: "[...]" / "[...]"

Do not add words. No words in any other language. No watermark.
```

---

## 5. Generar

- **Dos variantes a la vez**, siempre. Es barato y casi nunca salen las dos con el mismo error.
- **Pedí el formato apaisado desde la primera tirada**, lo más cerca posible de 1,92:1 (p. ej.
  1792 × 928). Hace falta un generador con tamaño libre: con 16:9 el reescalado deforma ~8 % y con
  3:2 ~28 %, y ninguno pasa la prueba del círculo (punto 8). Si sale así, se genera de nuevo.
- **Con algunos generadores, un banner de 1738 × 905 como referencia** hace que el resultado salga
  ya en esa medida: medilo antes de reescalar.
- **Si el generador es asíncrono y se corta la espera**, consultá el mismo trabajo otra vez. Mandar
  el pedido de nuevo se paga dos veces.

---

## 6. Revisar

Revisá cada variante contra el texto esperado, zona por zona. Si trabajás con un asistente de IA,
conviene que la revisión la haga un revisor aparte que reciba las imágenes, el texto esperado y la
foto de la experta, y devuelva una tabla.

Por cada variante:

- [ ] Cada palabra leída coincide con la esperada, diacríticas incluidas.
- [ ] Ninguna palabra en otro idioma.
- [ ] La cara es la de la experta (si hay).
- [ ] Anatomía sana: manos, dedos y **brazos** (contarlos).
- [ ] Ningún papel, tapa o pantalla en blanco.
- [ ] Precio y ancla correctos.

Juzgá al tamaño en que se ve en el checkout (unos 800 px de ancho). Una diacrítica de 7 px no se
ve; una letra revuelta en el título, sí. En celular (≈ 375 px) tienen que leerse al menos el
titular y el precio.

---

## 7. Corregir

1. **Guardá una copia de la mejor variante antes de reintentar.** La segunda pasada puede arreglar
   un error y romper otra cosa.
2. **Pasada de corrección:** la variante elegida como **única** referencia, con el pedido
   «Reproduce it IDENTICAL with ONLY these corrections: …», cada error ubicado y deletreado.
3. **Si el mismo error vuelve dos veces, cambiá las palabras de esa línea.** El generador copia el
   error de la referencia; con otra frase se destraba.
4. **Un texto chico de los objetos (hojas, tapas) que no se lee al tamaño final** se pide como
   «fine printed text, deliberately illegible», en vez de pelear por cada letra. Nunca para el
   titular, la lista ni el precio.
5. **Tope: 3 o 4 pasadas.** Te quedás con la mejor, que no siempre es la última.

---

## 8. Medida final

- Si no salió en 1738 × 905: reescalá directo a esa medida, sin recortar.
- **Medí un círculo** del banner (un sello, un check): ancho dividido alto tiene que dar entre
  **0,95 y 1,05**. Fuera de ese rango la imagen quedó deformada: se descarta y se genera otra. La
  geometría no se arregla a mano.

---

## 9. Guardar

- **Final:** `<carpeta del producto>/<idioma>/checkout/banner_checkout_<país>.png`.
- **Prompts, variantes y correcciones:** `checkout/_prompts/`.
- **Un banner reemplazado** pasa a `_prompts/` con el sufijo `_v1`. No se borra: es la referencia
  si hay que volver atrás.

---

## 10. Cargar en la plataforma

- Subí el PNG donde la plataforma lo pida: como imagen superior del checkout, a ancho completo.
- **Si la plataforma tiene diseño separado para celular y para computadora, se carga en los dos.**
  Ejemplo, Hotmart: Checkout Builder → fila superior → Imagen → tamaño Completo, en móvil y en PC.
- **Si la tienda cobra en varias monedas y el banner muestra el precio:** un checkout con su banner
  por moneda, o un banner sin precio.

---

## 11. Verificar en vivo

Abrí el checkout en una ventana sin sesión iniciada, a 375 px y a 1366 px de ancho:

- [ ] El banner carga (y no es el anterior guardado en caché).
- [ ] **El precio del banner es el del formulario**, en la moneda del país.
- [ ] **La garantía del banner es la que realmente da la plataforma** (mismos días; caso típico:
  la plataforma da 7 días y el banner promete 30).
- [ ] Nada quedó cortado arriba ni abajo.
- [ ] La experta (si hay) es la misma de la landing.

---

## Lista corta de control

- [ ] Caso elegido (A traducción / B nuevo) y referencia correcta.
- [ ] Colores de la marca en el prompt, no los de la maqueta.
- [ ] Experta (si hay) con la misma cara, objetos con contenido, anatomía sana.
- [ ] Cada palabra revisada, diacríticas incluidas, sin palabras de otro idioma.
- [ ] Sin parches a mano.
- [ ] 1738 × 905 y círculo entre 0,95 y 1,05.
- [ ] Guardado en `checkout/`, prompts en `_prompts/`.
- [ ] Cargado en celular y computadora, y verificado en vivo sin sesión.

---

## Por qué generador y no HTML: el caso que fijó el estándar

| | Banner armado en HTML | Banner con generador |
|---|---|---|
| Experta | Sostenía hojas en blanco | La misma cara, con 3 fichas impresas con contenido |
| Entregables | 4 tarjetas blancas planas con un ícono gris | 4 objetos fotografiados con su contenido a la vista |
| Cómo se veía | Montaje barato | Producto real |
