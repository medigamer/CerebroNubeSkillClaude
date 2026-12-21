---
name: checkout-impultienda
description: Monta y verifica de punta a punta el checkout de un infoproducto en Impultienda (impultienda.ar) y su embudo de upsells post-pago — crear/reciclar la tienda, poner el modo de cobro, la moneda y los Markets por país (precio exacto en lei, euros, coronas…), aplicar el diseño de checkout que mejor convierte (medido), cargar el producto principal con su entregable, crear los 3 upsells «solo post-compra», armar y ACTIVAR el funnel con downsells en árbol, cablear píxel de Meta + token de CAPI + Utmify, y hacer el recorrido completo como comprador. Usar siempre que el usuario mencione Impultienda o «impul», pida «armá el checkout», «configurá la tienda», «cargá los upsells», «configurá los markets», «el precio en lei/euros», «el diseño del checkout», «el post-pago», «el funnel de upsells», «por qué no se muestran mis upsells», «me cobra de más el downsell», «conectá el píxel a la tienda» o esté lanzando un ebook/PDF y necesite dónde cobrarlo. También cuando algo del checkout de Impultienda «no anda» (precio raro, moneda en pesos, pantalla negra, Purchase que no llega). No sirve para checkouts de Shopify, Hotmart ni Stripe directo.
---

# Checkout Impultienda — montaje y verificación del checkout + upsells post-pago

Impultienda es la pasarela argentina para vender ebooks/PDFs con checkout propio, order bumps,
bonos y un funnel de upsells después del pago. Este skill deja **una tienda cobrando bien**:
producto correcto, precio correcto, entregable real, upsells que se muestran y cobran lo que
deben, píxel que registra la compra. Todo se hace **por la interfaz web** (Claude in Chrome o el
navegador integrado) con la sesión del usuario; no hay API pública.

**Regla de oro:** el panel de Impultienda **miente por omisión**. Un «Guardar» puede no
persistir, una tarjeta puede decir «Listo» con el archivo equivocado, un upsell cargado puede no
mostrarse nunca. Por eso cada paso termina en una **verificación que relee el estado**, nunca en
«hice clic en Guardar». Al final se hace el recorrido entero como comprador.

**Qué hace el usuario y qué hacés vos.** Vos navegás, creás, tipeás nombres/precios/copys y
verificás. El usuario **pega los tokens** (píxel de Meta lo podés escribir, pero el **token de
CAPI, el de Utmify y la conexión del procesador de pagos** son credenciales: las pega o autoriza él), **elige
la moneda de una copia de tienda** (el selector lo bloquea el control de permisos) y **compra
addons** si falta cupo.

---

## 0. Antes de tocar nada: cupo, tienda y estado

1. **Cupo de tiendas.** Abrí `impultienda.ar/dashboard` y mirá el selector de tiendas. Plan Max
   base = 5 tiendas; con addons llega a 8. Si dice «Límite de tiendas alcanzado», no hay dónde
   poner el producto nuevo: o el usuario compra un addon (US$ 5/mes por tienda) o se **recicla**
   una tienda que no vende (ver §7, tiene consecuencias). **Una tienda = un solo producto
   principal**; no hay forma de meter una segunda oferta con checkout propio en la misma tienda.
2. **Identificá la tienda por el encabezado del panel, no por el slug.** Los slugs se reciclan y
   quedan viejos (`femmefatale` puede ser un producto griego de docentes). La única fuente es
   `dashboard/<slug>/inicio`, primeras dos líneas del `body.innerText`. Nunca deducir el
   producto por la URL ni por el `<title>` del storefront.
3. **Rutas que funcionan** (el panel es una SPA y varias rutas obvias cargan pantalla negra):
   ver la tabla en `references/panel.md`. Si algo queda en negro, cargá `/dashboard` y navegá
   desde ahí por URL directa.
4. Si el usuario ya tiene la tienda, corré **«Diagnosticar mi tienda»** (botón verde abajo a la
   derecha, en cualquier página de la tienda): 24 chequeos en ~40 s que nombran solos lo que
   falta (píxel sin token, producto sin PDF, funnel pausado). Releé el drawer **cuando termina**,
   no mientras dice «Chequeando… N de 24». Arrancar por acá ahorra toda la investigación.
   ⚠️ Ese drawer después **tapa los modales** del canvas y hace que un clic parezca no hacer
   nada: cerralo (`button[aria-label=Cerrar]` dentro del `[role=dialog]`) antes de seguir.

---

## 1. Tienda: modo de cobro y moneda

- Una tienda nueva **nace en pesos argentinos**. Para vender afuera: `configuracion` → Pagos →
  «Cambiar modo» → **Multidivisa**. El modo **no queda grabado hasta que se conecta un procesador
  de pagos** (paso 3 del asistente). El usuario conecta **el que tenga**: Whop, Stripe u otro de la
  lista que muestra el panel en Pagos; no todos tienen Stripe, y no hay que empujar a ninguno en
  particular. Es una autorización (OAuth o llaves) que hace él, no vos. Hasta
  entonces el checkout dice «todavía no puede recibir pagos» y muestra el precio como si el base
  fueran pesos (AR$ 15 en vez de US$ 14,90): **ese síntoma es el modo mal puesto, no un precio
  mal cargado**.
- **Multidivisa convierte solo** el precio base en USD a la moneda del comprador. No hay precios
  por país: el número redondo local se elige moviendo el base (para ~69 lei en Rumania el base
  va en USD 14,90, ratio ~4,6).
- **Markets** (moneda única + países agrupados con precio exacto por mercado) es el otro camino:
  requiere Multidivisa activa y después permite «Precios por mercado» dentro de cada ebook. Solo
  vale la pena cuando el precio local tiene que ser un número exacto (79 lei clavados). Detalle y
  trampas de guardado en `references/precios-y-entrega.md`.
- **Idioma de la tienda**: manda sobre emails, página de descarga, textos fijos del checkout
  («Subtotal», «Ya pagaste tu pedido») y el generador de ebooks. La lista no tiene rumano ni
  griego: para esos mercados los textos fijos quedan en el idioma elegido y el PDF se produce
  por fuera.
- **Markets: si el producto se vende en países con moneda propia o querés un precio redondo en
  euros, creá un market por moneda** (`dashboard/<slug>/markets` → Nuevo market: nombre, moneda
  ISO, países tildados; el buscador de países está en español) y después cargá el precio exacto
  en cada ebook, en «Precios por mercado». Procedimiento completo, trampas de guardado y
  verificación por país en `references/markets.md`. Es lo que evita los «11,91 lei».
- **La garantía del checkout se configura en Diseño de checkout → Apariencia → «Mostrar
  garantía» + «Días de garantía»**, y tiene que ser el mismo número que promete la landing
  (30 días en las tiendas medidas). Impultienda traduce el sello por país.
- Al terminar: el checkout está en **`<slug>.impultienda.ar/checkout`**. La raíz del subdominio
  es otra cosa (la landing propia de la plataforma, normalmente vacía). El botón de la landing
  del usuario apunta **siempre a `/checkout`**, y tiene que **arrastrar `location.search`**
  (UTM + fbclid) al href, si no la atribución muere en el clic a comprar.

---

## 1b. Diseño del checkout: aplicar la plantilla que mejor convierte

`dashboard/<slug>/personalizacion/diseno-checkout`. Hay 9 plantillas y una veintena de ajustes;
no se elige por gusto. El diseño que más convierte en las tiendas medidas (31,5 % de checkout a
compra, contra 12-13 % de las que usan otra plantilla) es el de `references/checkout-ganador.md`:
plantilla **Bambú**, banner del producto arriba + cuenta regresiva de 7 min debajo, resumen del
pedido arriba de todo, botón verde con **«QUIERO ACCESO AHORA»** traducido, sellos de confianza
con **garantía 30 días**, barra de compradores bajo el botón, cupos restantes abajo, y solo
**email + nombre + teléfono** (sin apellido ni dirección). Reproducirla tal cual en toda tienda
nueva, subir el banner del producto, traducir el botón, **Guardar** y verificar con «Ver como
<país>». Recién después, si el usuario quiere, se prueba otra cosa midiendo.

---

## 2. Producto principal y entregable

En `dashboard/<slug>/personalizacion/ebooks` hay tres bloques: **Producto principal (1)**,
**Bonos (0/5)** (gratis, suben valor percibido) y **Upsells (0/3)** («ebooks adicionales que se
ofrecen durante la compra»). Los productos se crean **acá**, no en «Diseño de checkout → Order
bumps» (eso es solo el estilo de las tarjetas) ni en «Marketing → Upsells post-compra» (eso es
solo el funnel, cuyo selector lista los ebooks ya creados).

1. **«Precio, título y más»** del principal: título en el idioma del mercado, precio base, precio
   original (tachado). El ancla tiene que ser **el mismo número que muestra la landing**.
2. **Entregable.** El comprador tiene que recibir material real en el momento en que paga. Dos
   caminos:
   - **PDF subido** («Subir PDF» / «Reemplazar PDF»). En Chrome, `file_upload` sí sube el
     binario, pero la página tiene un `input[type=file]` oculto **idéntico por cada tarjeta** y
     los refs se cruzan: subir el PDF de un bono puede **pisar el del principal sin aviso**.
     Antes de subir, dejar **un solo input** en el DOM (script en `references/panel.md`) y
     **recargar entre subidas**. Verificar con «Descargar PDF»: el título de la pestaña que abre
     es el nombre interno del archivo.
   - **«Link de descarga externa»**: si está cargado, reemplaza al PDF. Sirve para archivos
     grandes, para varios idiomas en la misma tienda (una página de descarga por idioma) y para
     que los compradores conserven su material aunque después se recicle la tienda. La página
     de descarga vive fuera de Impultienda (una Page de Shopify u otro host).
   - Si el material todavía no está producido cuando arranca la campaña, el PDF cargado es un
     **aviso corto de entrega en 24 h** (qué va a recibir y por dónde), y el material se produce
     dentro de ese plazo. **Nunca prender tráfico con el entregable vacío**: cada venta sin
     material es un reembolso o un contracargo.
3. **Imagen/mockup**: se sube desde el `input` del propio modal «Editar ebook» (junto a «Cambiar
   imagen»). Si se regenera el PDF con la IA de Impultienda, la plataforma **pisa el mockup
   propio**: volver a subirlo.
4. **Generador de ebooks con IA** (opcional): escribe en el **idioma de la tienda** y no se
   puede forzar por prompt. La **descripción del ebook es copy visible para el comprador Y
   prompt del generador**: no meter instrucciones ahí. El proceso está atado a la pestaña:
   **no recargar ni navegar** hasta que diga «Descargar» (10+ min por ebook).

---

## 3. Upsells: crear los 3 como «solo post-compra»

Impultienda da **3 ofertas adicionales en total**, combinadas entre order bumps y upsells
post-pago (addon: US$ 3/mes por upsell extra). El interruptor es el checkbox **«Disponible solo en
post-compra»** del modal «Agregar upsell»: apagado = order bump dentro del checkout; encendido =
solo en el funnel. Salvo que el usuario pida un bump, **los 3 van a post-pago**, que es donde
rinden (15-33 % de la facturación de una tienda sana).

Para cada upsell:
1. **Crear SIN archivos**: nombre, descripción (copy de tienda, en el idioma del mercado), precio,
   precio original, checkbox «solo post-compra». Si se inyectan imagen y PDF en el modal de
   creación, falla con «Llegaste al límite de upsells de tu plan (0/0)».
2. Después, entregable por **«Pegar link»** (link externo) o «Subir PDF» con la precaución del
   input único, e imagen desde «Editar ebook → Cambiar imagen».
3. **Un ítem es bono gratis en la landing O upsell pago en el checkout, nunca los dos.** Si la
   landing lo lista como «BONUS incluido» y acá se cobra, el comprador paga esperando recibirlo
   y el embudo se lo cobra después: reembolso seguro. Cruzar el stack de la landing contra la
   lista de upsells antes de seguir.

Cómo elegir y ordenar los upsells (descendentes en precio, sin producir material nuevo para los
downsells) está en `references/embudo.md`.

---

## 4. El funnel post-pago: crearlo, armar el árbol y ACTIVARLO

**Cargar el upsell como ebook NO lo pone a la venta.** Lo que lo muestra después de pagar es un
**funnel** en `dashboard/<slug>/marketing/post-compra`, que se crea aparte, **por tienda**, y
**nace pausado**. Es el paso que más se olvida: tiendas con los 3 upsells «Listo» y meses de
ventas sin post-compra porque nadie creó el funnel.

1. **Nuevo funnel.** El modal puede quedar tapado por el drawer de diagnóstico (§0.4). Dos modos:
   - **«Automático»**: pre-arma UpSell 1 (15 % off) y en la rama de rechazo DownSell 1 (40 % off),
     con reserva de 10 min. Las ofertas generadas por la plataforma **heredan bien la
     configuración de cobro**, que es justo donde las hechas a mano cobran de más. Es el default
     seguro si no hay un árbol pedido.
   - **«Disparar siempre»**: se dispara en toda venta y **se pre-arma solo** con los upsells
     marcados «solo post-compra», encadenados y con un downsell cada uno (15/20/25 % y
     40/45/50 %). Si no hay upsells tildados, se crea **vacío**. Es el modo para armar el árbol
     completo.
2. **Armar el árbol** (forma canónica: 3 upsells encadenados, cada uno con 2 downsells del
   **mismo producto** a −20 % y −50 %; acepte o rechace cualquiera de los tres precios, el
   comprador pasa al upsell siguiente; hasta 9 pantallas). Pasos y mecánica del canvas en
   `references/embudo.md`. Lo esencial:
   - Para crear una rama nueva **no uses «Crear downsell»: usá «Copiar de una oferta
     existente…»**. Una oferta creada con «Crear downsell» nace con **dos campos mal** y cobra de
     más: «Comparar contra» en «Precio original» y la unidad del descuento en «—».
   - Los dos downsells vuelven al upsell siguiente con el selector **«Conectar a una
     existente…»**: crear primero el nodo destino y después las ramas que apuntan a él.
   - El canvas se guarda solo; **cada oferta necesita su propio «Guardar»** desde el editor.
3. **Revisar cada oferta, una por una**, en el widget Upsell → Descuento:
   - **«Comparar contra» = «Precio de tienda».** La opción «Precio original» **no es un
     comparador: es la base de cobro**. Con descuento 0 cobra el precio tachado (US$ 49,90 en vez
     de 19,90). Toda oferta creada a mano nace en «Precio original».
   - **Unidad del descuento = «% Off»**. Con «—» un 50 se convierte en «$50 Off» sobre un producto
     de 19,90. Con Markets activo el «$ Off» está deshabilitado pero «—» no.
   - Textos: Heading/Body, Timer, botones («Pay Now» / «No, thanks» vienen en inglés), en el
     idioma del mercado. Merge tags: `{first-name}`, `{discount}`, `{price}`, `{compare}`,
     `{timer}`. **`{discount}` ya trae el `%`**: `{discount}% reducere` imprime «25%%».
     «Subtotal / Total / Ahorrás X %» no son editables: salen en el idioma de la tienda.
4. **Activar**: «Pausado» → «Activo» → **Guardar** → **recargar y volver al listado**: tiene que
   decir **ACTIVO**. El guardado es intermitente.
5. **Prueba de que se muestra**: en `dashboard/<slug>/estadisticas`, el bloque **«Upsells
   post-compra»** con tasa de aceptación tiene que existir (aparece con la primera venta). Si no
   existe el bloque después de vender, la tienda **no está mostrando** los upsells: volver a §4.

Un aviso para el usuario: el **email de entrega sale al confirmarse el pago** y no se puede
demorar. Algunos compradores abren el mail y descargan antes de ver el funnel; es normal que las
vistas superen a las decisiones.

---

## 5. Tracking: píxel, token de CAPI y Utmify

En `dashboard/<slug>/configuracion?tab=tracking`, por tienda:

1. **Pixel ID de Meta** (16 dígitos; un regex de 15 no lo encuentra). Escribir, `Tab`, esperar
   3 s, «Guardar cambios». La **X al final de la fila** es «Quitar este píxel»: borra píxel **y**
   token juntos (a veces pide un segundo clic), no vacía solo el token.
2. **Token de la API de Conversiones (CAPI)**: **sin token, Purchase viaja solo por navegador y
   puede perderse el 100 %**. El síntoma es un píxel que recibe PageView, ViewContent,
   InitiateCheckout y AddToCart pero **nunca Purchase**: no es el ID, es el token. Lo genera el
   usuario en Events Manager → el píxel → Configuración → API de Conversiones y lo pega él.
   Leer si un campo secreto está cargado con `!!input.value`, nunca imprimir el valor.
3. **Utmify** (opcional): campo tipo password, token generado en Utmify → Integrações → Webhooks
   → Credenciais de API; lo pega el usuario. Con Utmify + UTM en los anuncios, cada orden guarda
   un bloque **ORIGEN** (campaña, conjunto, anuncio) visible abriendo la orden o exportando el
   XLSX, que sirve aun cuando el píxel no reporte nada.
4. **Verificar lo que realmente sirve el checkout**, no lo que muestra el panel:
   ```bash
   curl -s https://<slug>.impultienda.ar/ | grep -o 'pixelIds = \[[^]]*\]'
   ```
   Y del lado de Meta, `ads_get_dataset_quality` lista los eventos que el píxel recibió alguna
   vez; si Purchase no está, nunca llegó. `ads_get_dataset_stats` con `aggregation: host` separa
   el tráfico de esta tienda del de otras que compartan píxel. El Purchase de Impultienda
   dispara en la **raíz** del dominio, no en un `/gracias`.
5. **El píxel también se verifica en la landing** (curl + grep del ID). Una landing en Shopify
   trae además el píxel de la app de Facebook de la tienda; hay que confirmar que el de la
   campaña está y que el viejo no.

Dato de lectura: el **InitiateCheckout de Impultienda se dispara al cargar la página de
checkout**, así que los «pagos iniciados» de Meta son clics al botón, no gente que empezó a
pagar. Una relación pagos iniciados → ventas de ~10 % es la conversión de la landing, no un
checkout roto.

---

## 6. Recorrido final como comprador (obligatorio antes de mandar tráfico)

1. Clic en el botón de la landing → llega a `/checkout` (no a la raíz) con los UTM en la URL.
2. El checkout se ve como la plantilla ganadora (banner, reloj, botón traducido, sellos con la
   garantía de la landing, tres campos) y, si hay markets, el precio es el número exacto en la
   moneda local. Precio y moneda **vistos desde el país del comprador**: el checkout multidivisa
   localiza idioma y moneda por IP, así que desde Argentina se ve en español y USD. Usar el
   previsualizador **«Ver como <país>»** en Personalización → Diseño de checkout antes de
   afirmar que algo está mal.
3. Producto principal con entregable real (abrir «Descargar PDF» o el link externo: responde
   200 y es el material correcto, en el idioma correcto).
4. Cada upsell: entregable real, «Precio de tienda», «% Off», copy en el idioma del mercado.
5. Funnel **ACTIVO** en el listado de `/marketing/post-compra`.
6. Píxel en `pixelIds` del storefront y en la landing; token de CAPI cargado.
7. Si hubo una compra de prueba o la primera venta real: en `/ventas/realizadas` aparece con
   hora, al abrirla trae el bloque ORIGEN, y el píxel registra Purchase en Events Manager.

Entregá al usuario una **lista de chequeo con ✅/❌ por ítem** y, si algo quedó ❌, qué falta y
quién lo hace (él o vos). Plantilla en `references/checklist.md`.

---

## 7. Reciclar o copiar una tienda (cuando no hay cupo)

- **«Copiar una tienda»** arrastra el **link de entrega del original** y sus upsells (el funnel
  no). Si la moneda de la copia queda en ARS, el precio se convierte a pesos con la tienda en
  USD (salió a US$ 26.500). Después de copiar, siempre: releer el precio base, cambiar el link de
  entrega, borrar los upsells ajenos, crear el funnel nuevo y revisar el modo de cobro.
- **Reciclar (rebrandear) una tienda** deja a los compradores anteriores **sin su material**: el
  mail que recibieron sigue funcionando pero el link ahora sirve el producto nuevo. Antes de
  reciclar: listar las órdenes aprobadas, dejar el material viejo publicado en una página
  externa y avisarles por mail. En la misma corrida: despublicar la landing vieja y apagar su
  campaña, porque el dominio no cambia y **la landing vieja sigue cobrando** el producto nuevo.
- **Borrar bonos/upsells** dispara un `window.confirm` nativo que congela la pestaña:
  `window.confirm=()=>true` por JS antes del clic.
- El panel etiqueta las ventas históricas con el **nombre actual** de la tienda: cruzar la fecha
  de la venta contra la fecha del reciclado antes de atribuirla a un producto.

---

## Mecánica del navegador (leer antes de automatizar)

Detalle en `references/panel.md`. Lo mínimo:
- **Una acción por llamada de JavaScript.** Un `javascript_exec` largo se corta a los 45 s y
  puede congelar la pestaña varios minutos. Los bucles van paso a paso dentro de un
  `browser_batch`.
- Contenteditables (textos del funnel): `focus()` + `execCommand('selectAll')` +
  `execCommand('insertText')`. Inputs y selects: setter nativo del prototipo + eventos `input` y
  `change`. **Excepción**: los campos de **Precios por mercado** solo aceptan clic real en sus
  coordenadas (`getBoundingClientRect`) y tipeo por teclado, un campo por guardada, `Tab`, esperar
  ~2 s, Guardar, **reabrir y releer**.
- La página «Diseño de tienda → Emails» tiene su propio selector y **cambia la tienda activa de
  todo el navegador**: después de visitarla, volver a elegir la tienda arriba a la izquierda.
- En el editor de una oferta, el panel de un widget necesita **dos clics**: el primero lo resalta,
  el segundo abre sus campos.
- La vista previa del funnel es un iframe de otro dominio: no se lee por JS; se ve entera con
  `transform: scale(0.42)` y screenshot.
- Nunca leer tokens de sesión ni el `localStorage` de autenticación para saltarse la UI.

## Referencias
- `references/panel.md` — rutas reales, qué carga en negro, trucos de DOM, subida de PDF segura.
- `references/embudo.md` — cómo elegir los upsells, el árbol de 3×3, mecánica del canvas.
- `references/precios-y-entrega.md` — Multidivisa vs Markets, precios por mercado, entrega
  multiidioma por link externo, PDF de aviso de 24 h.
- `references/checkout-ganador.md` — el diseño de checkout que mejor convierte (medido sobre 8
  tiendas) con cada ajuste, para reproducirlo.
- `references/markets.md` — crear markets por moneda, cargar el precio exacto por mercado en cada
  ebook y verificar por país.
- `references/checklist.md` — plantilla de la lista de chequeo final para entregar al usuario.
