# El panel de Impultienda: rutas, trampas y mecánica del DOM

## Rutas que funcionan

El panel es una SPA. Varias rutas que parecen lógicas cargan **pantalla negra** con solo el
botón de chat. Ir siempre por URL directa a estas:

| Para | Ruta |
|---|---|
| Todas las tiendas, ranking y últimos 10 pagos | `impultienda.ar/dashboard` |
| Resumen del día de una tienda (y su **nombre real** en el encabezado) | `impultienda.ar/dashboard/<slug>/inicio` |
| Estadísticas: ingresos, embudo, order bumps, **«Upsells post-compra»**, estado de órdenes | `impultienda.ar/dashboard/<slug>/estadisticas` |
| Órdenes con fecha y hora (y el bloque ORIGEN al abrir cada una) | `impultienda.ar/dashboard/<slug>/ventas/realizadas` |
| **Productos, bonos y upsells** | `impultienda.ar/dashboard/<slug>/personalizacion/ebooks` |
| **Funnel post-compra** | `impultienda.ar/dashboard/<slug>/marketing/post-compra` |
| Diseño del checkout (estilo de bumps, «Ver como <país>») | `impultienda.ar/dashboard/<slug>/personalizacion/diseno-checkout` |
| Píxel, token de CAPI, Utmify, Clarity | `impultienda.ar/dashboard/<slug>/configuracion?tab=tracking` |
| Pagos, modo de cobro, procesador (Whop / Stripe / otro) | `impultienda.ar/dashboard/<slug>/configuracion` (pestaña Pagos) |
| Markets (moneda + países) | `impultienda.ar/dashboard/<slug>/markets` (responde «Markets requiere Multidivisa» si no está el modo) |

**En negro:** `/dashboard/<slug>` pelado, `/dashboard/<slug>/marketing` a secas,
`/dashboard/<slug>/postpurchase`, `/dashboard/<slug>/ebooks`, `/dashboard/<slug>/diseno-ebooks`,
`/<slug>/ventas`. Una pantalla negra ahí **no prueba nada** sobre la tienda. Un clic en el menú
lateral puede no navegar a la primera.

## Las tres secciones que engañan por el nombre

| Sección | Lo que parece | Lo que es |
|---|---|---|
| Diseño de checkout → **Order bumps** | crear bumps | solo el **estilo** de las tarjetas (Minimalista / Clásica / Título+footer / Recuadro punteado / Oferta especial), colores, timer, texto del botón. Cero campos para crear. |
| Marketing → **Upsells post-compra** | crear upsells | solo el **funnel**. Su selector de producto lista los ebooks ya creados. |
| Personalización → **Diseño de ebooks** | editar PDFs | ✅ **acá se crean** el principal, los bonos y los upsells. |

## El drawer «Diagnóstico de tu tienda»

Botón verde abajo a la derecha en cualquier página de la tienda. 24 chequeos, ~40 s. Es la
primera cosa a correr en una tienda existente: nombra solo «tenés píxel pero NO el token de
conversiones», «producto sin PDF», etc. Releer el drawer cuando termina.

Después **tapa los modales** del canvas y de «Nuevo funnel»: el clic parece no hacer nada.
Cerrarlo antes de seguir:

```js
[...document.querySelectorAll('[role=dialog]')]
  .find(d => d.innerText.includes('Diagnóstico de tu tienda'))
  ?.querySelector('button[aria-label=Cerrar]')?.click();
```

## Qué persiste y cómo escribirlo (medido)

| Campo | Cómo escribirlo | Persiste |
|---|---|---|
| Contenteditables del funnel (Heading/Body del widget Texto, Heading del Timer) | `el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, texto)` | ✅ |
| Inputs (descuento, textos de botones, nombre de tienda, precio base USD) | setter nativo `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(el, v)` + `dispatchEvent(new Event('input',{bubbles:true}))` + `change` | ✅ |
| Selects del canvas («Conectar a una existente…», «Copiar de una oferta existente…») | setter nativo de `HTMLSelectElement` + `change` | ✅ y se guarda solo |
| **Precios por mercado** (modal del ebook) | **NO** aceptan setters ni `focus()` desde JS. Clic real en las coordenadas de `getBoundingClientRect()`, tipeo por teclado, `Tab`, esperar ~2 s, Guardar. **Un campo por guardada.** | ✅ solo así; **reabrir y releer** siempre |
| Botón «Crear downsell» del canvas | no responde a `.click()` sintético y queda fuera de pantalla | usar el select «Copiar…» en su lugar |
| Botón «Eliminar» de bonos/upsells | dispara `window.confirm` nativo que congela la pestaña (CDP timeout) | `window.confirm = () => true` antes del clic |

**Guardado:** los cambios de estructura del canvas se guardan solos (el «Guardar» de arriba
queda deshabilitado). **Cada oferta del funnel** y **cada modal de ebook** sí necesitan su
«Guardar», y aun así el guardado es intermitente: **verificar reabriendo**. Si un precio nuevo
supera al tachado viejo, cargar primero el tachado.

## Límite de 45 segundos

Un `javascript_exec` con varios `await sleep()` se corta a los 45 s y puede dejar la pestaña
congelada varios minutos (fallan inyección y screenshots). **Una llamada por widget / por
acción.** Los recorridos largos (abrir 20 órdenes para leer ORIGEN, etc.) van como una acción
por paso dentro de un `browser_batch`: clic, esperar ~3 s, leer, `Escape`, siguiente. Si la
pestaña se congela, abrir otra y seguir ahí; lo no guardado se pierde.

## Subir un PDF sin pisar otro

`file_upload` de Claude in Chrome **sí sube el binario** (se ve el
`POST .../storage/v1/object/downloads/<idTienda>/<idEbook>/<timestamp>.pdf`). Inyectar el
archivo por `DataTransfer` desde JS **no**: marca la fila como «con PDF» y deja el objeto viejo.

El peligro: hay un `input[type=file][accept="application/pdf"]` oculto **por cada tarjeta**
(principal, bonos, upsells), todos idénticos, y `find` devuelve refs que no corresponden a la
tarjeta pedida. Subir el PDF de un bono puede **pisar el del principal** sin ningún aviso.

Procedimiento seguro:
1. Dejar un solo input en el DOM (índice 0 = principal, 1 = primer bono, … en orden de
   aparición):
   ```js
   const ins=[...document.querySelectorAll('input[type=file][accept="application/pdf"]')];
   ins.filter((_,n)=>n!==OBJETIVO).forEach(i=>i.remove());
   ```
2. `find` → ahora hay uno solo → `file_upload`.
3. **Recargar la página** entre subidas (React vuelve a montar los inputs borrados).
4. Verificar: «Descargar ▾ → Descargar PDF» abre una pestaña cuyo **título es el nombre interno
   del archivo**. Ese título delata cuál quedó. El `object/list` del Storage tira 544 y no sirve.

Para archivos > 50 MB o que se sirven desde otro lado, usar «Link de descarga externa» (ver
`precios-y-entrega.md`).

## Imagen del ebook

Se sube desde el `input[type=file]` **del propio modal «Editar ebook»** (junto a «Cambiar
imagen»); ese input sí acepta `file_upload` sin ambigüedad. Impultienda **pisa el mockup propio**
cada vez que se regenera el PDF con IA: volver a subirlo después.

## Otras trampas del panel

- **«Diseño de tienda → Emails»** tiene su propio selector de tienda y **cambia la tienda activa
  de todo el navegador**: la navegación siguiente a otra URL redirige a esa tienda. Después de
  visitarla, volver a elegir la tienda en el selector de arriba a la izquierda.
- En el editor de una oferta, el panel de un widget necesita **dos clics**: el primero lo resalta
  en la lista, el segundo abre sus campos.
- La **vista previa** del funnel es un iframe de otro dominio: no se lee por JS ni se scrollea.
  Se ve entera con `iframe.style.transform='scale(0.42)'` + alto grande y screenshot. Tiene
  selector «Ver en: Moneda de la tienda (USD) / <market>» para confirmar el precio local.
- «Últimos pagos» del panel general muestra solo las **últimas 10 órdenes** de todas las tiendas:
  no sirve para contar. Las ventas de hoy se cuentan en `/ventas/realizadas` por hora. Las
  tarjetas de `/estadisticas` no dicen qué período muestran y el desplegable cambia de posición
  entre páginas: si las tiendas suman más que el panel general, un filtro está mal.
- **No leer el token de sesión** (`localStorage['sb-…-auth-token']`) para escribir al Storage
  por fuera de la UI: es exploración de credenciales y no hace falta, `file_upload` alcanza.
