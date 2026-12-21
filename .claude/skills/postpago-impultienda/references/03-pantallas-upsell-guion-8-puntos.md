# Pantalla de cada upsell: el guion de 8 puntos

Sirve igual para texto (plantilla sin VSL) y como guion del video (plantilla con VSL, `06`).
Plantilla base: `templates/postcompra-sin-vsl.html` (marca arriba → pasos → alerta con titular → producto → precio y botones).

## Los 8 puntos (obligatorios y en este orden) y dónde van
| # | Punto | Dónde en la plantilla |
|---|---|---|
| 1 | Felicitar y tranquilizar (compra bien hecha; el material llega en el plazo prometido) | `oto__h1` (primera línea) + inicio de `oto__sub` |
| 2 | Validar el producto principal y presentar un «pero» (el problema oculto) | `oto__h1 <em>` + `oto__sub` |
| 3 | Solución con nombre propio y **mecanismo real** (por qué funciona) | `oto__prod-t` + `oto__prod-s` + párrafo `oto__ex` |
| 4 | Escasez honesta | párrafo `oto__scar` sobre el precio |
| 5 | Entregables con números + 1 regalo secreto solo dentro del PDF | `oto__prod-list` (el regalo en `li.oto__gift`) |
| 6 | Ancla y pago único | `oto__price` (valor total tachado + `{price}` + «Pago único») |
| 7 | Garantía igual a la del checkout (ej. 30 días) | `oto__trust` |
| 8 | CTA de una sola vez («esta propuesta aparece una vez; un toque, sin reinsertar la tarjeta») | `oto__yes` + párrafo bajo el botón; `oto__no` debe sonar a renunciar al beneficio |

Los guiones de ventas suelen pedir en el punto 3 una explicación «pseudo-científica»: acá se reemplaza por el mecanismo REAL del producto. Nada que después no esté en el PDF.

## Reglas de copy
- Idioma del mercado, nativo (adaptado, no traducido literal).
- Sin `{first-name}` en el titular del upsell: si viene vacío queda «Felicitaciones, :». (La plantilla de downsell trae un script que limpia el nombre vacío.)
- **Escasez honesta (punto 4).** Verdaderas: «no se vende en la página principal», «esta pantalla no se repite después del pedido», «el precio de cliente vale solo ahora». No usar: «fue denunciado», «a la industria no le gusta», «era solo para alumnos», ni cuentas regresivas que se reinician.
- El «valor total» tachado se escribe fijo con la moneda del mercado. Los componentes suman exacto al ancla (ej. 35,60 + 14,90 + 8,50 = 59).
- Garantía y plazo de entrega iguales a los de la landing y el checkout (si el material se produce en 24 h, decir «dentro de las 24 horas», no «inmediato»).
- Descripción del producto (visible en Impultienda y en la pantalla) con los mismos números que el PDF.
- Palabras de marca: usar «regalo» en vez de «bonus», «upsell» o «stack» en el texto que ve el cliente.

## Adaptar la plantilla
1. **Paleta:** reemplazar los colores del bloque `.oto{ --bg0 … }` y los `rgba(121,40,202,…)` (violeta) y `rgba(255,0,128,…)` (magenta) por los de la marca. El generador (`scripts/`) lo hace con una tabla de reemplazos.
2. **Marca:** `oto__wordmark` (`Nombre <span>acento</span>`) y `oto__wordrule`; etiquetas de los pasos en el idioma.
3. `{product-image}` es la imagen de la oferta (portada 1000×1000 cargada en el producto).
4. **Botones:** `data-pp-accept` (cobra con la tarjeta guardada; CVV, 3DS y rechazos los maneja la plataforma) y `data-pp-decline` (siguiente paso). Sin ellos la plataforma avisa.
5. **Tokens disponibles:** `{price} {compare} {discount} {savings} {currency} {billing} {first-name} {timer} {product-title} {product-image} {order-number} {store-name} {thank-you-url}`. Lo que se cobra sale de la configuración de la oferta, no del HTML.
6. **Seguridad del editor/conector:** rechaza campos de tarjeta/CVV/contraseña, `<base>`, `<meta refresh>`, `<object>/<embed>`, formularios hacia afuera, iframes que no sean proveedores aprobados y `javascript:`. Un `<script>` en línea sí se admite (las máquinas y ruletas corren así).
7. Si el HTML nuevo es mucho más corto que el guardado, el conector lo frena (hay que confirmar que fue a propósito). Una oferta casi sin texto visible también se rechaza.
