# El diseño de checkout que mejor convierte (medido)

Medido el 2026-09-29 sobre 8 tiendas de Impultienda con historial completo («Todo» en
`/estadisticas`, embudo **Checkout → Compra** = visitas al checkout que terminaron en venta).
Es una comparación entre tiendas distintas (productos y países distintos), no un test A/B: el
producto y el tráfico pesan tanto como el diseño. Pero las dos tiendas que más convierten
comparten el mismo diseño, y la que menos convierte usa otro.

| Tienda (país) | Visitas al checkout | Ventas | **Checkout→Compra** | Aprobadas / intentos de pago | Order bump aceptado | Upsell post-pago aceptado |
|---|---|---|---|---|---|---|
| **Trusa 3R (RO)** | 460 | 145 | **31,5 %** | 84 % | 0 % (sin bump) | 10 % |
| HACCP Pronto (IT) | 181 | 53 | 29,3 % | 76 % | 17 % | 11 % |
| Sostegno Pronto (IT) | 1.924 | 397 | 20,6 % | 75 % | 21 % | 6,8 % |
| Apoio Pronto (PT) | 419 | 81 | 19,3 % | 70 % | 17 % | 8,6 % |
| Comoara Faraonului (RO) | 184 | 30 | 16,3 % | 79 % | 47 % | 0 % (sin funnel) |
| Citesc și Înțeleg (RO) | 753 | 102 | 13,6 % | 84 % | 25 % | 7,4 % |
| Sostegno GR (GR) | 441 | 58 | 13,2 % | 78 % | 12 % | 13 % |
| 500 Football Sessions (RO/PT/GR) | 122 | 15 | 12,3 % | 88 % | 7 % | 0 % |

Lectura: la banda normal para un infoproducto de 12-20 USD está en **13-20 %** de checkout a
compra. **Arriba de 25 % es excelente**, abajo de 12 % hay que revisar precio, moneda y diseño.
La tasa de **aprobación de intentos de pago** (70-88 %) depende del procesador y de las tarjetas
del país, no del diseño: no se optimiza desde acá.

## La plantilla ganadora: el checkout de Trusa 3R

Configuración exacta de `Personalización → Diseño de checkout` en la tienda que convierte
31,5 %. Reproducirla como punto de partida en toda tienda nueva y recién después tocar.

### Plantilla de diseño
**Bambú.** (Las otras: Impultienda, Llama, Aurora, Violeta, Kiwi, Ámbar, Duo, Bolsa.)
En Bambú el checkout arranca con la barra «Checkout seguro», el **banner del producto**, el
**resumen del pedido plegado con el precio a la vista**, la cuenta regresiva y recién después
el formulario. El comprador ve qué compra y cuánto paga antes de escribir nada.

### Bloques
| Zona | Bloque | Ajuste |
|---|---|---|
| Arriba del checkout | 1. **Imagen** | el banner del producto (1738×905, con el mockup y el nombre) |
| Arriba del checkout | 2. **Cuenta regresiva** | **7 min**, texto automático («La oferta termina en 07:00», barra roja) |
| Abajo del checkout | **Cupos restantes** | **12 cupos**, texto automático |

Orden importante: **imagen primero, reloj después**. La tienda que peor convierte tiene el reloj
arriba de la imagen y otra plantilla.

### Apariencia del checkout
| Campo | Valor |
|---|---|
| Color del botón de pago | `#00b837` (verde) |
| Color de precios y descuentos | `#0400ff` (azul) |
| Fondo del checkout | `#ffffff` |
| Texto del botón de pago | **«QUIERO ACCESO AHORA»** en el idioma del mercado (RO: «VREAU ACCES ACUM»; IT: «VOGLIO ACCEDERE OGGI»). Nunca «Pagar». |
| Resumen de compra | **Arriba de todo** |
| Pago exprés (wallets arriba de todo) | **apagado** |
| Anuncio de bonos en el resumen | **Cantidad** («+N bonos gratis») |
| Tamaño de imagen del producto | 100 % |
| Sellos de confianza | **Sellos** (4 insignias en círculo: pago seguro, contenido aprobado, datos protegidos, garantía) |
| Mostrar garantía | **encendido**, **30 días**. Tiene que ser el mismo número que promete la landing. |

### Order bumps (estilo de las tarjetas, aunque no haya bump)
| Campo | Valor |
|---|---|
| Estilo de la card | **Clásica** |
| Botón de upsell | automático |
| Texto «Sumá a tu compra» | automático (traducido) |
| Mostrar timer de la oferta | encendido, minutos automáticos (9-13) |
| Texto del botón de upsell | automático («+ Agregar a tu compra») |
| Mostrar descripción de upsells | encendido |
| Tamaño de imagen de upsells | 100 % |

### Barra superior
Mostrar barra: **sí** · texto automático («Checkout seguro», traducido) · candado: **sí** ·
colores automáticos (barra blanca, letra gris, candado verde).

### Barra de compradores
Mostrar: **sí** · posición: **Bajo el botón** · texto automático («{n} personas están comprando
ahora mismo», traducido).

### Datos del comprador
| Campo | Valor |
|---|---|
| Mostrar títulos de los campos | sí |
| Mostrar «Aquí recibirás tu producto…» | sí |
| Pedir dirección (entrega/facturación) | **no** |
| Email | obligatorio (fijo) |
| Teléfono | **sí** |
| Nombre | **sí** |
| Apellido | **no** |

Tres campos y nada más. Cada campo extra es un motivo para irse.

## Cómo aplicarla en una tienda nueva

1. `dashboard/<slug>/personalizacion/diseno-checkout`, abrir cada acordeón y dejarlo como la
   tabla. Los botones de opción (plantilla, resumen, sellos, posición) se ven seleccionados en
   gris claro; los interruptores encendidos en azul.
2. Subir el banner en «Arriba del checkout → Imagen» (imagen del producto con nombre y mockup;
   1738×905 con zona segura, porque en el teléfono se recorta a los lados).
3. Traducir el texto del botón de pago al idioma del mercado. Es el único texto propio: todo lo
   demás queda automático para que Impultienda lo traduzca por país del comprador.
4. **Guardar** y verificar con **«Ver como <país>»** (arriba de la vista previa) en escritorio y
   en móvil: barra, banner, precio en la moneda local, reloj, botón traducido, sellos con
   «Garantía 30 días», barra de compradores debajo del botón, cupos abajo.
5. Dejar constancia en el checklist final: plantilla Bambú, banner, 7 min, 12 cupos, 30 días.

## Qué NO cambiar sin medir
- Pedir apellido o dirección.
- Poner el reloj arriba de la imagen o sacar el resumen del pedido de arriba.
- Cambiar el texto del botón por «Pagar» o «Comprar».
- Bajar la garantía por debajo de lo que dice la landing (el sello y la landing tienen que
  coincidir).
