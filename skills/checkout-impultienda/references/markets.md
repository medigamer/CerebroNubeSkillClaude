# Markets: cobrar en la moneda del país con un precio exacto

Un **market** agrupa países por moneda de cobro y, opcionalmente, fija un precio exacto por
mercado en cada ebook. Sin markets, la tienda en Multidivisa convierte sola el precio base en USD
y el comprador ve decimales raros (11,91 lei en vez de 11,90). Con markets, el rumano ve
«79 lei» clavados, el italiano «11,90 €», el checo «299 Kč».

## Cuándo crear markets
- Siempre que el producto se venda en un país con moneda propia (RON, CZK, PLN, HUF, GBP, SEK,
  DKK, NOK, CHF, BRL, MXN…) o en la eurozona con un precio redondo en euros.
- Si la tienda vende a un solo país en USD, no hace falta.

## Requisitos
- **Multidivisa activa** y el **procesador de pagos conectado** (lo hace el usuario). Hasta
  entonces `/markets` responde «Markets requiere Multidivisa» y nada se guarda.
- Con Markets activo, los descuentos del funnel son **solo en porcentaje** («$ Off» se deshabilita).

## Paso 1 — crear el market

`dashboard/<slug>/markets` → botón **«Nuevo market»** (arriba a la derecha; a veces hace falta
un segundo clic, o usar «Editar» sobre uno existente para ver el mismo formulario).

| Campo del formulario | Qué poner |
|---|---|
| **Nombre** | corto y en minúsculas: `ron`, `grecia`, `cehia`, `eurozona`. Es interno. |
| **Moneda de cobro** | el código ISO: RON, EUR, CZK, PLN, GBP… La lista tiene ~120 monedas. Aviso al elegir algunas: «PayPal no acepta cobros en RON»: los compradores de ese market no ven PayPal. |
| **Países** | tildar uno por uno con el buscador («Buscar país por nombre o código»). **Los nombres están en español**: Rumanía aparece con «Ruman», no con «Romania»; Chequia con «Chequia». También se puede tipear el código (RO, CZ). Atajos: «+ Eurozona», «+ Latinoamérica (no AR)», «+ Norteamérica», «+ Reino Unido», «+ Asia Oriental». |

**Guardar cambios**. El listado muestra cada market con su moneda y sus países.

Regla de armado: **un market por moneda**, con todos los países que cobran en esa moneda. Los
países que no estén en ningún market caen a **USD con conversión automática** (excepción: si la
tienda tiene MercadoPago, Argentina siempre cobra en ARS por MercadoPago).

Ejemplo para un producto lanzado en Rumania, Italia y Grecia:
- `ron` → RON → RO
- `euro` → EUR → IT, GR (o «+ Eurozona» entero si el precio en euros sirve para todos)

## Paso 2 — cargar el precio exacto en cada ebook

El market solo define moneda y países. **El monto va dentro de cada ebook** (principal, bonos con
precio y los 3 upsells): `personalizacion/ebooks` → «Precio, título y más» → acordeón
**«Precios por mercado»** (dice «N configurados») → dos campos por market: **precio** y **precio
original** (tachado).

Cómo cargarlos sin que se pierdan (medido, el guardado es intermitente):
1. Clic real en el campo (coordenadas de `getBoundingClientRect`; `focus()` desde JS a veces no
   escribe y los setters nativos no persisten).
2. Tipear por teclado, `Tab`, **esperar ~2 s**, recién ahí «Guardar».
3. **Un campo por guardada.** Precio y precio original juntos se pisan. Si el precio nuevo supera
   al tachado viejo, cargar primero el tachado.
4. Reabrir el modal, expandir el acordeón y **releer**. Si falta uno, recargarlo y guardar de nuevo.

Elegir el número **directo en la moneda local** (79 lei, 11,90 €, 299 Kč), no convertido desde
USD ni desde el precio del competidor. El ancla (tachado) también en moneda local y **el mismo
número que muestra la landing**.

Los precios de los upsells del funnel salen de estos mismos campos: el porcentaje de descuento se
aplica sobre el monto del market (11,90 × 0,8 = 9,52 lei) y se muestra con el badge «−20 %».

## Paso 3 — verificar por país

- `Diseño de checkout` → **«Ver como <país>»**: el checkout tiene que mostrar la moneda e idioma
  del market (Rumania → «Plătește 79 RON»; Grecia → griego y 17,90 €).
- En el editor de cada oferta del funnel, la vista previa tiene selector «Ver en: Moneda de la
  tienda / <market>»: confirmar el precio rebajado.
- **Nunca juzgar desde la IP propia**: desde Argentina el checkout se ve en español y en USD
  aunque los markets estén perfectos.

## Qué NO cambia con un market
El archivo entregado, el idioma de los emails y de la página post-compra, el banner del checkout
y los nombres de los upsells. Un market es moneda + precio, nada más. Para otro idioma en la misma
tienda, ver la entrega por link externo en `precios-y-entrega.md`.

## Desactivar
El botón «Desactivar Markets y volver a Multidivisa» borra la lógica por país: todos vuelven a la
conversión automática desde el precio base. No tocarlo en una tienda que vende.
