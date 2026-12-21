# Verificación final y métricas

## Checklist (✅/❌ con evidencia; no afirmar sin releer)
**Producto y precios**
- [ ] Cada upsell: nombre, descripción (con los números reales del PDF), imagen, «solo post-compra», entregable cargado (el PDF existe), precio base y **precio exacto por mercado**, tachado = ancla.
- [ ] Cruce con la landing: ningún upsell figura también como regalo.
- [ ] Mercados con precios fijos viejos (de países que ya no se usan) listados y limpiados por el dueño de la cuenta.

**Funnel**
- [ ] Leer el estado (`ver_postcompra` o el panel): 3 upsells al 0 % y 6 downsells con los % elegidos (releer tras editar en el panel; los clics del canvas pueden fallar en silencio).
- [ ] Árbol: las únicas ramas que terminan en la página de gracias son aceptado del U3, aceptado del downsell 1 del U3 y las dos del downsell 2 del U3. El resto está conectado al upsell siguiente.
- [ ] Orden de las pantallas en el demo: primero el % chico, luego el grande.
- [ ] Funnel **ACTIVO** (releer); página de agradecimiento en el idioma del mercado.

**Pantallas**
- [ ] El HTML guardado tiene los botones `data-pp-accept` y `data-pp-decline`, sin avisos de la plataforma; los dígitos de los carretes (`OBJ`) o el número de la rueda = descuento real.
- [ ] Sin texto de ejemplo ni de otro producto/idioma; sin palabras prohibidas («bonus», «upsell» en lo que ve el cliente).
- [ ] Una captura renderizada de cada tipo de pantalla, mirada por una persona antes de cargar.
- [ ] Si hay VSL: `CTA_DELAY_SEC` en el número real (no 0), `VID` y `MEMO` distintos por página, y el botón sale a los segundos previstos.

**Recorrido como comprador** (demo del funnel): «rechazo todo» (U1 → D1a → D1b → U2 → D2a → D2b → U3 → D3a → D3b → gracias) y «acepto todo» (U1 → U2 → U3 → gracias), en cada tienda; los tokens `{price}` y `{discount}` aparecen reemplazados; el botón del juego da el resultado.
- [ ] **Precio en la moneda del país:** el demo NO lo prueba. Hacer una compra de prueba desde ese país, o abrir la primera orden real y comparar lo cobrado con lo esperado.
- [ ] Mail de entrega: no se puede demorar; avisar que parte de los compradores descarga antes de ver el upsell.

**Tienda lista para anunciar** (`estado_onboarding` o el diagnóstico del panel): puede cobrar; pasarela operativa (el cobro de 1 clic exige un procesador con tarjeta guardada); píxel presente en la landing y en el checkout (buscar el ID en el HTML de las dos páginas); token CAPI cargado (lo pega el dueño de la cuenta); suscripción al día; ebooks de regalo con su entregable.

## Métricas después de vender
- **Aceptación por oferta e ingreso por visitante** en estadísticas → «Upsells post-compra» y analytics del funnel (hoy / 7 / 30 / 90 días).
- **Ticket promedio (AOV) = facturación ÷ clientes** (no ÷ ventas). Meta mínima: **30 USD** (o el equivalente) por tienda; es un piso, no un techo. Si no llega: subir el precio del U2, revisar el U1 (aceptación < 15 %), rotar lo que baje.
- Revisar cada ~50 ventas; no tocar lo que gana; rotar solo lo que baja. Una oferta con < 5 % de aceptación y muchas vistas: revisar la pantalla (promesa, mecanismo, precio) antes de cambiar el producto.
- Downsells: comparar aceptación de D1a/D1b antes y después de cambiar de mecánica; no comparar entre países.
- Meta suele subestimar las ventas si no cuenta los adicionales; con upsells el punto de equilibrio no es el precio del front: agregar la columna «valor de conversión de compras promedio».
- **Atribución por anuncio:** poner `utm_id={{ad.id}}` en la plantilla de UTM de los anuncios; sin ese parámetro algunas herramientas cruzan por nombre y parte de las ventas queda «sin atribuir». Las ventas con funnel post-compra tardan ~20 minutos en llegar a Meta y a las herramientas de atribución.
- Tasa de conversión de la tienda (ventas pagadas ÷ clics en el enlace del anuncio): objetivo 2 % o más; por debajo, el problema es la landing o el checkout, no el anuncio.

## Cierre
Anotar donde se lleve el registro del producto: el árbol, los precios por mercado, los IDs de las ofertas, las pantallas usadas, los descuentos y los pendientes (token CAPI, suscripción, compra de prueba por país).
