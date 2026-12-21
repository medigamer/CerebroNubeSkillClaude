# El embudo post-pago: qué ofrecer, el árbol y la mecánica del canvas

## Qué ofrecer como upsell

- **Upsells encadenados y descendentes en precio**: el 1 es el más caro, el 3 el más barato. El
  comprador acaba de pagar; cada pantalla siguiente le pide menos.
- **Lo que se cobra acá NO puede estar en la landing como bono gratis.** Un ítem es bono
  (incluido, en la landing) o upsell (pago, acá). Si la landing lo promete «incluido» y el
  funnel lo cobra, el comprador paga esperando recibirlo: reembolso y reseña mala. Cruzar el
  stack de la landing contra la lista antes de crear nada.
- **Los downsells no son productos nuevos**: son **el mismo upsell dos veces más, con
  descuento**. Cero material extra que producir.
- Cada upsell necesita entregable real (PDF o link externo) igual que el principal. Un upsell
  «Listo» con el PDF de aviso de 24 h es una venta sin producto.
- Ticket de referencia en infoproductos de 12-20 USD: upsells de 6-15 USD, order bump (si se
  usa) de 4-8. El post-compra sano pesa **15-33 % de la facturación** de la tienda y la tasa de
  aceptación medida está en 7-15 %.

## El árbol canónico (3 × 3 = hasta 9 pantallas)

```
UPSELL 1 (precio pleno) ──acepta──────────────────────────────┐
   └─rechaza→ DOWNSELL 1.1 (−20 %) ──acepta───────────────────┤
                └─rechaza→ DOWNSELL 1.2 (−50 %) ──acepta──────┤
                              └─rechaza──────────────────────┴─→ UPSELL 2
UPSELL 2 (mismo patrón: 2 downsells) ──────────────────────────→ UPSELL 3
UPSELL 3 (mismo patrón) ───────────────────────────────────────→ entrega
```

**La regla del flujo:** acepte lo que acepte, el upsell o cualquiera de sus dos downsells, el
comprador **pasa al upsell siguiente**. Si rechaza los tres precios, también. Nadie sale del
embudo hasta terminar los 3 upsells. El precio ancla (tachado) se mantiene igual en los tres
escalones de un mismo producto: lo que baja es el precio de venta.

Por qué así: el descuento escalonado rescata al que no compró por precio sin quemar el margen
del que sí pagaba pleno, y encadenar los tres multiplica las chances de subir el ticket.

## Crear el funnel

`dashboard/<slug>/marketing/post-compra` → **Nuevo funnel** (cerrar antes el drawer de
diagnóstico si está abierto, tapa el modal).

| Modo | Qué genera | Cuándo usarlo |
|---|---|---|
| **Automático** | UpSell 1 (15 % off) y, en rechazo, DownSell 1 (40 % off), reserva de 10 min. Ofertas generadas por la plataforma: heredan **«Precio de tienda»** y **«% Off»**, es decir cobran bien. | Cuando el usuario quiere algo que funcione ya, con un solo upsell. Bloqueado si no hay ningún upsell creado. |
| **Disparar siempre** | Se dispara en toda venta. Se pre-arma con los upsells tildados «solo post-compra», encadenados, un downsell cada uno (15/20/25 % y 40/45/50 %). Sin upsells tildados nace **vacío**. | Para el árbol completo. Después se reescribe a la escalera pedida (0 % / −20 % / −50 %). |

El funnel tiene 3 pasos (Triggers · Upsells · Página de agradecimiento) y **nace Pausado**.

## Mecánica del canvas

Cada nodo abre dos ramas: **aceptado** y **rechazado**. En el DOM, después de cada par
«X aceptado / X rechazado» vienen las dos ramas en orden: el primer `<select>` o botón después
del par es la rama **aceptada**.

Para cada rama hay tres controles:
- **«Crear upsell» / «Crear downsell»** → crea una oferta nueva desde un ebook y abre su editor.
  **No usarlo.** La oferta nace con «Comparar contra: Precio original» (cobra el tachado) y con
  la unidad del descuento en «—» (un 50 se vuelve «$50 Off»). Además el botón no responde a
  `.click()` sintético y queda fuera del viewport.
- **«Copiar de una oferta existente…»** (`<select>`) → duplica una oferta ya bien configurada.
  La copia hereda «% Off» y «Precio de tienda»; solo hay que cambiarle el número del descuento y
  los textos. **Este es el camino para crear los downsells**: copiar el upsell padre (o una
  oferta auto-generada) y ponerle −20 % / −50 %. Se dispara por JS con el setter nativo de
  `HTMLSelectElement` + `change`.
- **«Conectar a una existente…»** (`<select>`) → apunta la rama a un nodo que ya existe. Es lo
  que hace que los dos downsells **vuelvan al upsell siguiente** en vez de terminar el embudo.
  Solo lista ofertas que ya existen: **crear primero el nodo destino y después las ramas que
  apuntan a él**.

Orden que funciona para el árbol de 3:
1. Crear UPSELL 1, UPSELL 2 y UPSELL 3 (uno por rama «aceptado» encadenada), y guardar cada uno.
2. En «rechazado» de UPSELL 1: copiar UPSELL 1 → DOWNSELL 1.1, descuento 20 %. Su «aceptado» →
   conectar a UPSELL 2.
3. En «rechazado» de DOWNSELL 1.1: copiar → DOWNSELL 1.2, descuento 50 %. Sus dos ramas →
   conectar a UPSELL 2.
4. Repetir para UPSELL 2 (→ UPSELL 3) y UPSELL 3 (→ fin/entrega).

Los cambios del canvas se guardan solos. **Cada oferta se guarda desde su editor.**

## Revisar cada oferta (las 9)

En el editor: widgets **Texto** (Heading + Body), **Timer** (Heading), **Upsell** → Producto ·
Descuento · Badge · Imagen · Botones · Detalles · Resumen de precio · Layout. El panel de un
widget necesita dos clics.

Checklist por oferta:
- [ ] **Producto** correcto (el selector lista solo los ebooks de Diseño de ebooks).
- [ ] **Descuento → «Comparar contra» = «Precio de tienda».** «Precio original» es la base de
      cobro y con 0 % cobra el tachado.
- [ ] **Unidad = «% Off»** (no «—»). Con Markets activo «$ Off» está deshabilitado; el
      porcentaje se aplica sobre el monto de cada mercado y sale con decimales (11,90 × 0,8 =
      9,52): se muestra bien porque al lado va el badge «−20 %».
- [ ] Textos en el idioma del mercado: Heading, Body, Timer, botón Aceptar («Pay Now») y
      Rechazar («No, thanks»). Merge tags: `{first-name}`, `{discount}`, `{price}`, `{compare}`,
      `{timer}`. **`{discount}` ya incluye el `%`.**
- [ ] «Subtotal / Descuento / Total / Ahorrás X %» y el «Encabezado de orden» («Ya pagaste tu
      pedido») **no son editables**: salen en el idioma de la tienda. Para mercados fuera de la
      lista de idiomas (rumano, griego) quedan así; avisarlo.
- [ ] Vista previa con el selector de moneda del market: el precio local es el esperado.
- [ ] **Guardar** y reabrir.

## Activar y probar

1. «Pausado» → «Activo» → Guardar → recargar → el listado dice **ACTIVO**.
2. Tras la primera venta, en `/estadisticas` tiene que existir el bloque **«Upsells
   post-compra»** con vistas / aceptadas / rechazadas. Si no existe, el funnel no está mostrando.
3. Lectura normal: muchas vistas y pocas decisiones, porque el email de entrega sale al pagar y
   parte de los compradores descarga sin mirar la oferta. No es un funnel roto.

## Límites conocidos

- 3 upsells por tienda en el plan base (addon: US$ 3/mes por extra), contando bumps y post-pago.
- El funnel y sus textos son **uno por tienda**: si la tienda sirve a dos idiomas por link
  externo, el comprador del segundo idioma ve el post-pago en el idioma del primero.
- Downsell pre-compra (modal de salida del checkout) existe con los mismos widgets; es lo más
  parecido a un bump sin tocar el checkout.
