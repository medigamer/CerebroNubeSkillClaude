# Lista de chequeo final (plantilla para entregar al usuario)

Copiar, completar con ✅ / ❌ y, en cada ❌, decir qué falta y quién lo hace.

```
CHECKOUT IMPULTIENDA — <producto> · <país> · <slug>.impultienda.ar · <fecha>

TIENDA
[ ] Nombre del panel = producto correcto (leído en /inicio, no por el slug)
[ ] Modo de cobro: Multidivisa / Markets · procesador de pagos conectado (<Whop / Stripe / otro>)
[ ] Markets: <uno por moneda: ron/RON/RO, euro/EUR/IT+GR…> · precio exacto cargado en cada ebook
[ ] Moneda que ve el comprador desde su país («Ver como <país>»): <moneda> <precio>
[ ] Idioma de la tienda: <idioma>

DISEÑO DE CHECKOUT (plantilla ganadora, ver checkout-ganador.md)
[ ] Plantilla Bambú · banner del producto arriba · cuenta regresiva 7 min · cupos 12 abajo
[ ] Botón verde «QUIERO ACCESO AHORA» traducido · resumen arriba de todo · sellos + garantía <30> días = landing
[ ] Barra superior con candado · barra de compradores bajo el botón
[ ] Campos: email + nombre + teléfono (sin apellido, sin dirección)

PRODUCTO PRINCIPAL
[ ] Título en el idioma del mercado
[ ] Precio <x> · precio original <y> = los mismos números que la landing
[ ] Entregable real: PDF (<nombre interno>) / link externo (<URL>, responde 200) — en el idioma correcto
[ ] Imagen/mockup cargada

UPSELLS (N/3)
[ ] U1 <nombre> · <precio> · «solo post-compra» · entregable real · no figura como bono en la landing
[ ] U2 …
[ ] U3 …

FUNNEL POST-PAGO
[ ] Existe en /marketing/post-compra y dice ACTIVO (verificado tras recargar)
[ ] Árbol: U1 → (D1.1 −20 % → D1.2 −50 %) → U2 → (…) → U3 → (…) → entrega
[ ] Cada oferta: «Comparar contra: Precio de tienda» · unidad «% Off» · textos en <idioma> · guardada
[ ] Vista previa en moneda del mercado: precios correctos

TRACKING
[ ] Pixel ID <16 dígitos> en Tracking y en `pixelIds` del storefront (curl)
[ ] Token de CAPI cargado (lo pega el usuario) — sin token, Purchase se puede perder
[ ] Utmify: token cargado (opcional) · UTM en los anuncios nuevos
[ ] El píxel de la campaña está en la landing y el viejo no

RECORRIDO COMO COMPRADOR
[ ] Botón de la landing → /checkout (no la raíz) y arrastra ?utm…&fbclid
[ ] Precio y moneda correctos desde el país del comprador
[ ] Primera venta (real o de prueba): aparece en /ventas/realizadas con hora, trae bloque ORIGEN,
    y Purchase llega al píxel

PENDIENTES DEL USUARIO
- <token de CAPI / conectar el procesador de pagos / addon / …>
```

## Cómo se lee un ❌ frecuente

| Síntoma | Causa habitual | Sección del SKILL.md |
|---|---|---|
| Checkout en AR$ o «todavía no puede recibir pagos» | Modo de cobro no grabado: falta conectar el procesador de pagos (Whop, Stripe u otro) | §1 |
| Precio local con decimales raros (11,91) | Sin market o sin precio por mercado en ese ebook; conversión automática | markets.md |
| Checkout→Compra por debajo de 12 % | Otra plantilla, reloj arriba de la imagen, campos de más, precio no redondo | checkout-ganador.md |
| Upsells cargados pero nunca se muestran | No hay funnel, o está Pausado | §4 |
| Downsell cobra el precio tachado | «Comparar contra: Precio original» | §4.3 |
| Descuento sale «$50 Off» | Unidad en «—» | §4.3 |
| Píxel recibe todo menos Purchase | Falta el token de CAPI | §5 |
| Meta marca 0 ventas y la tienda factura | Píxel ciego: contar en /ventas/realizadas | §5 |
| Comprador viejo no puede bajar su material | Tienda reciclada sin migrar compradores | §7 |
| El PDF del principal cambió sin querer | Input de archivo ambiguo al subir un bono | panel.md |
| Clic en «Nuevo funnel» no hace nada | Drawer de diagnóstico tapando el modal | §0.4 |
| Pantalla negra en una ruta | Ruta no soportada por la SPA | panel.md |
