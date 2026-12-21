# Precios, moneda y entrega

## Los dos modos de cobro

| | Multidivisa (default para vender afuera) | Markets |
|---|---|---|
| Qué hace | Convierte el precio base en USD a la moneda del comprador según su país | Agrupa países por moneda y permite un **precio exacto por mercado** |
| Precio local | Sale de la conversión: se elige el base para que caiga en un número lindo (USD 14,90 ≈ 69 lei, ratio ~4,6) | Se tipea el número exacto (79 lei) por ebook y por market |
| Requisito | Un procesador de pagos conectado (Whop, Stripe u otro de la lista de Pagos; lo conecta el usuario con el que tenga) | Multidivisa activa + procesador conectado |
| Dónde | `configuracion` → Pagos → «Cambiar modo» | Menú lateral → Markets (moneda + países) y después dentro de cada ebook |
| Descuentos del funnel | % Off | Solo % Off («$ Off» deshabilitado) |

**El modo no queda grabado hasta conectar el procesador de pagos.** Elegir Multidivisa y «Continuar» en el
asistente no guarda nada: al volver, la tienda sigue en moneda única y `/markets` responde
«Markets requiere Multidivisa». Mientras tanto el checkout muestra la moneda base y avisa que
«todavía no puede recibir pagos». Corolario: en una tienda recién creada o copiada, **los precios
por mercado no se pueden clavar hasta que el usuario conecte su procesador**.

**Una tienda nueva nace en pesos argentinos.** Si el checkout muestra AR$ 15 para un producto de
US$ 14,90, es el modo, no el precio.

## Precios por mercado (solo con Markets)

**Dónde:** dentro del modal «Precio, título y más» de cada ebook, en un acordeón colapsado
**«Precios por mercado»** (entre «Precio original» y «Link de descarga externa»), que dice
«N configurados». No están en la sección Markets.

Al expandirlo hay **dos campos por market** (precio y precio original) en el mismo orden que la
lista de Markets. Vacío = conversión automática (sale 11,91 lei en vez de 11,90).

Cómo cargarlos, porque el guardado es intermitente:
1. Clic real en el campo por coordenadas (`getBoundingClientRect`): `focus()` desde JS a veces
   no escribe, y los setters nativos **no persisten** en estos campos.
2. Tipear por teclado, `Tab`, **esperar ~2 s**, recién ahí «Guardar». Si se guarda enseguida, el
   campo vuelve al valor viejo sin avisar.
3. **Un campo de market por guardada.** Precio y precio original juntos: uno pisa al otro. Si el
   precio nuevo supera al tachado viejo, cargar primero el tachado.
4. Después de escribir el último campo, enfocar y desenfocar otro campo para que el `blur` real
   se dispare.
5. **Reabrir el modal, expandir el acordeón y releer.** Si falta uno, recargar solo ese y volver
   a guardar. Nunca dar por hecho el «Guardar».

El buscador de países usa los nombres **en español**: Rumanía se encuentra con «Ruman», no con
«Rom» ni «Romania».

Consejo de precio: en la moneda local se elige el número directo (79 lei, 11,90 €), nunca
convertido desde el precio del competidor ni desde USD con centavos raros.

## Entrega

### Tres formas de entregar

| Forma | Cuándo |
|---|---|
| **PDF subido** al ebook (Subir / Reemplazar PDF) | Un solo idioma, archivo < 50 MB, material terminado. Ver la subida segura en `panel.md`. |
| **Link de descarga externa** («Precio, título y más» del principal; «Pegar link» en cada upsell). Si está cargado, reemplaza al PDF. Las tarjetas muestran la etiqueta LINK EXTERNO. | Archivos grandes · varios archivos · varios idiomas en la misma tienda · proteger a los compradores si después se recicla la tienda (la página vive fuera de Impultienda). |
| **PDF de aviso de entrega en 24 h** | Solo cuando el material todavía no existe al prender la campaña. Es un PDF corto: qué va a recibir, por dónde y que llega dentro de las 24 h. El material se produce dentro de ese plazo. No es «bienvenida», es un aviso. |

**Nunca cobrar sin entregar.** Un producto que vendió 27 veces entregando el aviso de 24 h sin que
nadie produjera el material terminó en reclamos y reembolsos. En cada chequeo: abrir «Descargar
PDF» o el link externo y confirmar que es el material real, en el idioma correcto.

### Página de entrega externa (varios idiomas o varios archivos)

- Una página con un botón de descarga por archivo, más instrucciones de uso. Los PDFs se sirven
  desde un CDN (Shopify Files u otro). Tope típico de 20 MB por archivo en Shopify; un PDF largo
  se comprime con `save(garbage=4, deflate=True)` de PyMuPDF.
- La URL pelada de un CDN se cachea: un archivo corregido se sube con **nombre nuevo** (`-v2`).
- Si la página sirve a **varios idiomas**, hay que **ocultar de verdad** los que no son el
  activo (`display:none` + botón con JS y `<noscript>` que muestre todo), con default al mercado
  más grande. Anclas `#it #fr` que solo hacen scroll dejan los tres bloques visibles y el
  comprador ve «archivos en otro idioma» y pide reembolso.
- Arriba, un aviso que **nombre qué archivo es qué cosa** (cuál trae las fichas ilustradas, cuál es
  el documento de texto). Es la línea que evita el reclamo «no hay fichas con imágenes» cuando
  sí las hay más abajo.

### Qué cambia y qué no por mercado

Con Markets, «Ver como <país>» en Diseño de checkout confirma idioma y moneda del checkout
(Francia → francés y 11,90 €). Lo que **no** cambia por país: el banner/imagen del checkout, el
nombre de los upsells, las páginas del funnel post-compra, los emails y la página de descarga
(idioma de la tienda). Un mercado en otro idioma dentro de la misma tienda ve esas piezas en el
idioma principal: se avisa al usuario y se decide si alcanza o si conviene tienda aparte.

### Generador de ebooks de Impultienda (IA)

- Escribe en el **idioma de la tienda**; no se puede forzar por prompt (probado con bloques en
  mayúsculas en la descripción: salió en inglés igual). Idiomas disponibles:
  ES/EN/PT/FR/IT/DE/NL/PL/SV/DA/NO/FI/SR/AR. Para rumano, griego, checo, etc., el PDF se produce
  por fuera y se sube.
- La **descripción del ebook es copy visible Y prompt**: no meter instrucciones ahí.
- «Generar todos» pide el estilo una vez (Revista / Editorial / Notas al margen / Collage) y
  lanza los tres en paralelo. Más de 10 min por ebook. **El proceso está atado a la pestaña: si
  se recarga o navega, vuelve a cero.** Consultar el avance leyendo el DOM sin navegar.
- Cada regeneración **pisa el mockup propio**: volver a subir la imagen.
