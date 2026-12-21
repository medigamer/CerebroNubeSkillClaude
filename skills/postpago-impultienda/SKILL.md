---
name: postpago-impultienda
description: Diseña, arma y verifica el backend post-pago de un infoproducto en Impultienda: qué 3 upsells vender según el producto (el mismo problema mejor resuelto, el problema siguiente y, si encaja, un GPT de soporte 1 a 1), el árbol con 2 downsells por upsell, las pantallas HTML (upsell con el guion de 8 puntos, con texto o con video VSL/BCL; downsells con juego de ruleta, tragamonedas o casino, cada uno con un descuento distinto), el entregable real, los precios por país, la activación del funnel y el recorrido como comprador. Usar cuando se hable de upsell post-pago, downsell, OTO, ruleta, tragamonedas, tragaperras, casino, VSL, BCL, «video del upsell», «el post-compra», «el backend», «subir el ticket promedio», «qué upsell le pongo a mi producto» o al lanzar un producto nuevo en Impultienda. No sirve para order bumps del checkout ni para checkouts de otras plataformas.
---

# Post-pago en Impultienda

Esta skill lleva de «qué más le vendo a quien ya me compró» a «funnel activo y probado». Trae adentro el método, las plantillas HTML, un generador de pantallas y la lista de verificación: no necesita nada externo.

**Qué es el post-pago.** Después de que el cliente paga, y antes de la página de gracias, se le muestran ofertas de un clic (cobran con la tarjeta ya cargada). Cada una es un **upsell**. Si lo rechaza, se le muestra el mismo producto con descuento (**downsell**), dos veces, y después pasa al siguiente upsell. Sube el ticket promedio sin pagar más anuncios.

## Leer primero
1. `references/01-metodo.md`: estructura, precios, métricas.
2. `references/02-que-vender-segun-producto.md`: cómo decidir los 3 upsells (incluye el GPT de soporte).
3. Antes de diseñar nada, juntar: la oferta del producto, su avatar (a quién le vende), la landing, el idioma/moneda de cada mercado, la garantía del checkout y los colores de la marca.

## Flujo (9 pasos)
1. **Diseñar los 3 upsells** (`02`). Upsell 1 = el MISMO problema mejor resuelto (más fácil y rápido). Upsells 2 y 3 = el problema SIGUIENTE que aparece al usar lo comprado. Precios: el 1.º caro, **el 2.º el más caro, el 3.º el más barato de los tres**; el ticket promedio objetivo es un piso, no un techo. Moneda del país, número elegido directo (nunca convertido). El «valor total» tachado suma exacto con lo que lista la pantalla.
2. **Producir el entregable real** de cada upsell (normalmente un PDF por idioma + portada cuadrada) ANTES de activar. Lo que la pantalla promete (cantidad de preguntas, de páginas, el regalo secreto) tiene que estar en el archivo.
3. **Crear los productos en la tienda** como upsell «solo post-compra»: nombre, descripción, precio base, precio exacto por mercado, imagen y PDF (`05`).
4. **Crear el funnel «Disparar siempre» y armar el árbol** (`05`): 3 upsells × 2 downsells del MISMO producto; acepte o rechace, pasa al upsell siguiente.
5. **Descuentos:** upsells al 0 %. Downsells con porcentajes poco redondos y distintos entre sí (ej. 21 % → 52 %, 24 % → 47 %, 22 % → 53 %).
6. **Pantallas de upsell** (`03`) con el guion de 8 puntos, sobre `templates/postcompra-sin-vsl.html` (texto) o `templates/postcompra-con-vsl.html` (**VSL/BCL con video**, `06`).
7. **Pantallas de downsell** (`04`) con una mecánica de juego por pantalla (ruleta, tragamonedas, casino); el premio mostrado es el descuento real.
8. **Cargar el HTML** de cada oferta (modo «HTML propio») y dejar el funnel **ACTIVO**.
9. **Verificar** (`07`): recorrido completo como comprador, página de gracias en el idioma, precio en la moneda del país con una compra de prueba.

## Generar las pantallas más rápido
`scripts/construir_pantallas.py config.json` arma TODAS las pantallas (upsells y downsells) desde las plantillas, con tus textos, descuentos y colores. Empezar de `scripts/config.ejemplo.json` (producto ficticio en español). Salida en `out/`. Siempre mirar una captura antes de cargar (`07`).

## Reglas que evitan los errores caros
- Un ítem es regalo en la landing O upsell pago, nunca los dos.
- Sin order bump hasta que el producto esté verificado: los 3 lugares van a post-pago.
- Escasez honesta: «no se vende en la página principal y esta pantalla no se repite» es verdad; inventar denuncias, «solo alumnos» o cuentas regresivas que se reinician, no.
- Garantía y plazo de entrega iguales en la landing, el checkout y las pantallas.
- El «valor total» tachado se escribe fijo en el HTML (en ofertas creadas por el conector `{compare}` es el precio de venta, no el tachado).
- Los números del premio (ruleta/carretes) se escriben a mano y deben coincidir con el descuento configurado.
- Credenciales (tokens de píxel, de pasarelas) las pega el dueño de la cuenta, no una IA.
- Comprobar leyendo el estado final; un «Guardar» del panel o del conector puede no aplicarse.

## Archivos
- `references/`: `01-metodo` · `02-que-vender-segun-producto` · `03-pantallas-upsell-guion-8-puntos` · `04-downsells-gamificados` · `05-impultienda-paso-a-paso` (con conector o a mano en el panel) · `06-vsl-bcl-con-video` · `07-verificacion-y-metricas`.
- `templates/`: `postcompra-sin-vsl.html`, `postcompra-con-vsl.html`, `downsell-ruleta.html`, `downsell-maquina.html`, `downsell-casino.html`.
- `scripts/`: `construir_pantallas.py`, `config.ejemplo.json`, `canvas-helpers.js`. `LEEME.txt`: cómo instalarla y probar el generador.

Referencia: creada para el curso Sin Filtros.
