# Impultienda paso a paso (con conector o a mano en el panel)

Hay dos formas de hacer lo mismo:
- **Con el conector (MCP) de Impultienda** (herramientas `impultienda_*`, plan que lo incluya). Todo ESCRIBE en la tienda real; lo que reemplaza algo pide vista previa + token de confirmación.
- **A mano en el panel** de Impultienda, con los mismos pasos (columna «En el panel»).
Si no se tiene el conector, esta guía sirve igual. Nunca afirmar «se ve bien» sin recorrer el demo o hacer una compra de prueba.

## Los pasos
| Paso | Con el conector | En el panel |
|---|---|---|
| Ver el estado | `ver_postcompra` (store_id): ofertas con `oferta_id`, tipo, descuento, precio | Marketing → Post-compra |
| Crear cada upsell como producto | `crear_producto` (tipo upsell, `solo_post_compra: true`) y `editar_producto` (nombre, descripción, tachado, imagen) | Productos → Nuevo → tipo upsell, marcar «solo post-compra» |
| Precio | `fijar_precio` (base USD + tachado) y `precio_por_pais` (market_id + item_id, en la moneda del mercado; vista previa → token) | Producto → Precios por mercado (un precio exacto por país) |
| Entregable | `cargar_entregable` (modo `link`, o `subir` → `curl -X PUT -H "Content-Type: application/pdf" --data-binary @archivo.pdf "<url>"` → `confirmar`; hasta 50 MB) | Producto → Entregable → subir el PDF |
| Funnel | `crear_funnel_postcompra` (solo si no hay ninguno; crea y ACTIVA) y `agregar_oferta_postcompra` (suma upsell + downsell al final de la cadena) | Marketing → Post-compra → Nuevo funnel, modo **«Disparar siempre»** |
| Descuentos | `modificar_oferta_postcompra` (`descuento_pct` o `precio_final`; `aplicar_a` upsell / downsell / ambas) | Cada oferta → widget «Descuento» → «Descuento automático» → Guardar |
| Pantallas | `guardar_html_postcompra` (html, reemplazos o restaurar versión; vista previa → token → confirmar), `leer_html_postcompra`, `alternar_html_postcompra` | Cada oferta → modo **«HTML propio»** → pegar el archivo |
| Activar | `alternar_funnel_postcompra` | Interruptor del funnel en «Activo» |
| Página de gracias | `configurar_agradecimiento` (título, mensaje con `{email}`, botón) | Post-compra → página de agradecimiento (poner el idioma del mercado) |
| Diagnóstico | `estado_onboarding`, `ver_pagos`, `estado_pasarela`, `campanas_utm` | Diagnóstico de la tienda |

Cuidado con el conector: `modificar_oferta_postcompra` con `aplicar_a: downsell` **pisa todos los downsells** del producto. Si hay que dar un % distinto a cada downsell, se hace por oferta (panel o canvas).
El conector no borra ni archiva nada (tiendas, productos, funnels, ofertas): eso es del dueño de la cuenta en el panel. Los funnels viejos de una tienda reciclada se REUSAN.

## El canvas: armar el árbol de ramas
El árbol (qué pasa si acepta o rechaza) se arma en el canvas del panel: `…/marketing/post-compra/<funnel_id>?tab=upsells` (el editor de una oferta: `/offer/<oferta_id>`).
- Cada nodo tiene, por rama (aceptado / rechazado) vacía, dos selectores: **«Conectar a una existente…»** y **«Copiar de una oferta existente…»**. Hay también «Crear upsell/downsell»: **no usarlo**, nacen con «Comparar contra: Precio original» y unidad «—» y cobran de más.
- **Copiar crea una oferta NUEVA** (hereda «% Off» y «Precio de tienda», no las ramas) y abre su editor: volver a la URL del funnel.
- Árbol canónico: en el «rechazado» de cada upsell, **copiar** el downsell (eso crea el 2.º downsell en su propia rama «rechazado»); luego **conectar** al upsell siguiente la rama «aceptado» de ambos downsells y el «rechazado» del 2.º. Terminan en la página de gracias solo: aceptado del U3, aceptado del downsell 1 del U3 y las dos ramas del downsell 2 del U3.
- Descuento de la 2.ª oferta: dentro de `/offer/<id>`, abrir el widget «Descuento» (a veces hacen falta 2-3 clics), poner el número en «Descuento automático» y **Guardar**. Si el clic por coordenadas no guarda, hacer clic por JavaScript en el botón «Guardar». **Releer siempre con `ver_postcompra`** (el panel guarda de forma intermitente).
- «Intercambiar lugar con otra oferta» (ícono ⇄ del nodo) corrige un orden invertido sin tocar HTML ni descuentos. El orden real lo da el demo, no los rótulos «DownSell N».
- Cerrar el cajón «Diagnóstico de tienda» si tapa los modales. Borrar una oferta abre un `window.confirm` que congela la pestaña: lo hace una persona.
- Automatizar el canvas desde el navegador: una acción por llamada de JavaScript (una llamada larga se corta a los ~45 s) y pausas cortas. `scripts/canvas-helpers.js` trae tres ayudas (`__grp`, `__pick`, `__setDiscount`).

## Recorrido como comprador sin cobrar
Panel del funnel → «Compartir demo»: `https://<tienda>.impultienda.ar/post-purchase/demo?t=<token>`; con `&offer_id=<id>` abre una oferta puntual. Los botones avanzan sin cobrar ni sumar estadísticas y termina en `/post-purchase-done/demo`.
El demo muestra el precio en la moneda base (USD) si se abre desde Argentina: **no prueba el precio en la moneda del país**. Para eso hace falta una compra de prueba desde ese país o mirar la primera orden real.

## Trampas medidas
1. «Comparar contra: Precio original» es la base de cobro (con 0 % cobra el tachado). Las ofertas del conector y las copiadas de ellas nacen con «Precio de tienda»; revisar toda oferta hecha a mano.
2. Con «Markets» activo el descuento solo puede ser porcentaje; `{discount}` ya trae el «%».
3. Precios por mercado: vacío = conversión automática (puede salir 11,91 en vez de 11,90). Fijar cada precio.
4. Un upsell cargado no se muestra solo: lo muestra el funnel, que nace pausado (el del conector ya se activa). El bloque «Upsells post-compra» de estadísticas aparece con la primera venta.
5. Reciclar una tienda deja a los compradores anteriores sin su material y deja funnels y estadísticas viejas: avisar antes.
6. Mercados con precios fijos viejos siguen cobrando: listarlos al terminar.
7. Si la suscripción de la plataforma figura `past_due`, pueden recortar funciones (el post-pago es de plan pago).
8. El mail de entrega sale al pagar y no se demora; transferencia bancaria y dLocal Go no pasan por el funnel.
9. Sin token de la API de Conversiones (CAPI) el evento Purchase viaja solo por navegador y puede perderse: lo carga el dueño de la cuenta (`configurar_tracking` con `pixel_de_otra_tienda` copia el de otra tienda propia).
10. Las credenciales (tokens, pasarelas) las pega la persona dueña de la cuenta; una IA no las escribe.
