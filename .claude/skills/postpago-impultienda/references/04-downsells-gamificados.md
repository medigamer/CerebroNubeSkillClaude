# Downsells con juego: ruleta, tragamonedas y casino

Tres mecánicas, todas «amañadas» a propósito: la persona juega y el premio siempre es el descuento REAL de la oferta. Sube la sensación de premio sin regalar más margen del planeado. Las plantillas están en `templates/`.

| Mecánica | Plantilla | Cómo se amaña | Qué se cambia |
|---|---|---|---|
| **Ruleta** | `downsell-ruleta.html` | 8 porciones; `WIN_INDEX` (base 0) = porción ganadora; la rueda frena ahí con una pequeña variación dentro de la porción | los 8 `%` de `.ds__seg` (la ganadora = el descuento real), el «NN% OFF» del resultado, colores, emoji del centro |
| **Tragamonedas** | `downsell-maquina.html` | 3 carretes; `OBJ=['5','0','%']` = lo que muestran al frenar (dígitos del descuento + «%»); con palanca | `OBJ`, «PREMIO · N.º NN», el «NN% OFF», textos, nombre del producto, paleta |
| **Casino / cajón** | `downsell-casino.html` | mismo motor de carretes (`OBJ`) con otra piel (cajón/combinación) | `OBJ` y los mismos textos; la URL del mockup (viene con un marcador `REEMPLAZAR-URL-FIJA`) |

Todas usan los tokens `{price} {compare} {savings} {discount} {first-name} {product-image} {timer}`; el botón de pago es `data-pp-accept` y el «no, gracias» `data-pp-decline`. Sin JavaScript la oferta se ve abierta (degradación) y respetan `prefers-reduced-motion`.

## Reglas del método
1. **Descuento distinto en cada downsell** y distinto entre upsells, con porcentajes «feos»: 21 y 52 (no 20 y 50 redondos). Si dos pantallas son idénticas al 50 %, en la segunda la persona nota que está arreglado. Ejemplo de tres escalones: U1 21 → 52 · U2 24 → 47 · U3 22 → 53.
2. **Variar la mecánica por escalón** cuando se pueda (U1 ruleta + máquina, U2 casino + ruleta, U3 máquina + casino): quien ve tres veces la misma máquina se da cuenta.
3. **Cada pantalla tiene su propia rueda/máquina.** En el primer downsell de cada upsell el premio es el MÁXIMO de la rueda; en el segundo hay porcentajes más altos que no le tocan (rueda `[45,25,30,38,60,52,70]` con ganador 52).
4. **Nunca resaltar el número ganador** con tamaño o color: lo delata antes de girar. Todas las porciones con el mismo estilo; posición ganadora distinta en cada rueda (en la plantilla es la 4.ª).
5. **Redondear hacia abajo**: el descuento real debe ser igual o mayor al anunciado (37 → 18 USD es 51,4 %: se anuncia 50 %). Los números de la rueda se escriben a mano y tienen que coincidir con el descuento configurado en la oferta; en el botón usar `{discount}` (lo pone la plataforma) como control cruzado.
6. Colores de la paleta de la marca; con paleta pastel, números en color oscuro.
7. La persona gira, frena en su descuento y **recién ahí aparece el botón de pago**. El juego reemplaza al delay del video: los downsells NO llevan video.
8. Texto: 1.er downsell «Espera un momento… si fue por el precio, tengo algo guardado»; 2.º «Última vuelta: esta vez hay descuentos más altos». Mencionar el contenido del producto con sus números reales y la garantía. Tono de empatía y sacrificio visible («prefiero perder yo esos 7 dólares antes de que tú pierdas la oportunidad»).
9. El `{timer}` de la plantilla lo maneja la oferta (reserva de ~10 min). Es de la plataforma; no agregar timers propios que se reinicien.
10. Los textos «Subtotal / Total / Ahorras X %» y el encabezado «Ya pagaste tu pedido» no son editables y salen en el idioma del COMPRADOR (por IP): en idiomas no soportados caen en el idioma por defecto.

## Cómo se aplica el descuento real (ver `05`)
Upsell 0 %; downsell 1 = «a» y downsell 2 = «b» con el porcentaje elegido; comparar contra «Precio de tienda» y unidad «% Off» (las ofertas creadas por el conector ya vienen así). La oferta «copiada» en el canvas es la NUEVA; verificar cuál queda primera en el recorrido (demo) y, si está invertida, usar «Intercambiar lugar con otra oferta».

## Generar las pantallas
`python3 scripts/construir_pantallas.py config.json`:
- `"downsell_tipo": "maquina"` (por defecto) o `"ruleta"` (cada uno de los 3 downsells puede llevar su propio `"tipo"`). Con ruleta el script pone el porcentaje ganador en la 4.ª porción y completa las otras 7 con premios menores (se pueden fijar con `ruleta_otros`, 7 números más bajos que el ganador).
- El **casino** usa la misma mecánica de carretes que la máquina: copiar `downsell-casino.html`, cambiar a mano `OBJ`, «PREMIO · N.º NN», «NN% OFF», los textos y la URL del mockup (o generar con `maquina` y cambiar solo la piel).
- Cada reemplazo exige que el texto original exista en la plantilla: si falla, la plantilla cambió y hay que ajustar el script, no forzarlo.

Después renderizar con Chrome headless y **mirar** la captura antes de cargar (`07`). Chrome desde un script: lanzarlo con `Popen` + espera + `kill` (no se cierra solo), `--virtual-time-budget`, y para ver el resultado del juego, hacer clic en el botón con un `setTimeout` dentro de la página.
