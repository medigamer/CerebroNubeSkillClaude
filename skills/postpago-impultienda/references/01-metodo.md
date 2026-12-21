# Método del backend post-pago

## Por qué importa
El backend (lo que se vende después del primer pago) permite pagar el tráfico más caro que la competencia y es lo único que ella no puede ver en la biblioteca de anuncios. Ejemplo: front de 27 con AOV 27 tolera un CPA de hasta ~27; con AOV 45 (ratio 1,7) tolera ~44.
Referencias de mercado (orientativas): aceptación del upsell 1 entre 7 % y 15 % con texto; 20-35 % es el objetivo con video bien hecho; piso aceptable 15 %. El post-pago sano pesa 15-33 % de la facturación de una tienda. Ratio AOV/front sano ≥ 1,5 (hasta 2-2,5 en digital).

## Estructura (Impultienda da 3 lugares; los 3 van a post-pago)
```
U1 ─acepta→ U2 ─acepta→ U3 ─→ gracias
 └rechaza→ D1a ─acepta→ U2             U2 rechaza → D2a → D2b → U3
              └rechaza→ D1b ─ambas→ U2       U3 rechaza → D3a → D3b → gracias
```
- 2 downsells por upsell, del MISMO producto, cada uno con descuento distinto. Acepte o rechace cualquier pantalla, pasa al upsell siguiente; nadie sale hasta terminar los 3. Hasta 9 pantallas.
- Un downsell del mismo producto no ocupa cupo de upsells; uno con producto distinto sí.
- El order bump (oferta dentro del checkout, antes de pagar) se agrega recién cuando el producto está verificado. El post-pago vende más que el mismo producto ofrecido como bump y no mete fricción antes del pago.
- Modo «Disparar siempre»: sale después de cualquier compra aprobada. El modo «Automático» arma un funnel por producto comprado (más ofertas para editar).
- No pasan por el funnel las ventas por transferencia bancaria ni dLocal Go (no hay cobro repetible con un clic). Stripe, MercadoPago, PayPal, Whop e Impul Pay sí.

## Escalera de precios
- **Regla recomendada:** upsell 1 caro, **upsell 2 el más caro**, upsell 3 el más barato de los tres. El producto más completo/valioso va segundo.
- Punto de partida según el precio del front F: U1 ≈ 1,3-1,5 F · U2 ≈ 2-2,3 F · U3 ≈ 0,8-1 F. Hay un techo: si el U1 no vende, bajarlo y probar de nuevo; los dos downsells permiten arrancar con precio de lista alto (un 12 con descuento de 50 % ya es 6).
- Referencia de otro operador: front 27 → 37 · 97 · 27 (el más caro va segundo); front 19 → 29 · 19 · 10. Su regla: el primero cuesta entre 1× y 3× el front.
- El ticket promedio objetivo es un **piso** (p. ej. 30 USD), no un techo: cuanto más, mejor, si los productos resuelven un problema mayor.
- Precios por mercado exactos en moneda local (en Impultienda: «Precios por mercado» de cada producto); el base en USD solo sirve para el mercado por defecto.
- Ancla (precio tachado) = suma exacta de lo que lista la pantalla.

## Downsells con juego
Ver `04`. Cada downsell es una pantalla donde la persona gira/tira y recién ahí aparece el botón de pago; el juego reemplaza al video y justifica el segundo intento. Porcentajes distintos por escalón y por upsell, nunca resaltar el número ganador.

## Cómo se valida
- Ciclo de una semana, producto por producto. Métrica clave: **ingreso por visitante** de cada adicional, no solo la tasa.
- KPI de bump/upsell: aceptación > 20 % como meta; si una oferta cara vende 2-3 % mientras la primera vende 30 %, se revisa la cara. Medir cada ~50 ventas.
- **No cambiar el equipo ganador**: rotar solo lo que baja. No escalar un mes con los mismos tres sin testear.
- La **descripción** convierte más que la imagen o el título.
- AOV = facturación ÷ clientes (no ÷ ventas). En Meta agregar la columna «valor de conversión de compras promedio»: con upsells el punto de equilibrio no es el precio del front.
- Las ventas con funnel post-compra tardan ~20 minutos en llegar a Meta/Utmify (no al panel).

## Entrega vs. pantalla del upsell
En Impultienda el mail de entrega sale al confirmarse el pago y no se puede demorar; parte de los compradores abre el mail y descarga antes de ver el upsell. Es normal que las vistas superen a las decisiones.

## Hipótesis a probar (una por vez)
1. Video VSL en el upsell 1 sube la aceptación de 7-15 % a 20 % o más. 2. El upsell más caro en 2.ª posición rinde más que una escalera descendente. 3. Un GPT de soporte como OTO se vende a 5-10× el front. 4. Bajar el front + post-pago da más volumen con el mismo AOV. 5. Retrasar el mail de entrega sube la aceptación. 6. Descuentos distintos por downsell suben la aceptación del downsell.

## Otras vías (fuera del embudo)
Downsell diferido por mail (misma oferta con ~30 % a la semana), email de largo plazo, comunidad de WhatsApp, downsell pre-compra (modal al tocar «Atrás» en la landing).
