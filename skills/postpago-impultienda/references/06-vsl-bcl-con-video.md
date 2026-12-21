# VSL / BCL: el upsell con video

**BCL = VSL = la carta de ventas en video** (Video Sales Letter) puesta en la pantalla del upsell post-pago. En lugar de que el comprador lea la oferta, un video corto (vertical, de 5 a 8 minutos) se la cuenta con el guion de 8 puntos (`03`), y el botón de compra aparece recién cuando el video llega al momento de decir el precio.

## Cuándo usarlo y cuándo no
- **Sí:** en los **upsells** (el 1.º primero, es el que más tráfico recibe). Es donde el texto convierte 7-15 % y un video bien hecho apunta a 20-35 % (piso aceptable: 15 %).
- **No:** en los **downsells**. Esos llevan juego (ruleta, tragamonedas, casino) y no video: el juego reemplaza al video y justifica el segundo intento.
- **Cuándo:** es una hipótesis a medir, no una verdad. Lo sano es lanzar con la plantilla de texto, y cuando el producto ya tiene ventas, probar 2 semanas con video y 2 semanas sin, comparando aceptación del U1 e ingreso por visitante. No generalizar antes de medir.

## Plantilla y configuración
Archivo: `templates/postcompra-con-vsl.html`. Con el generador, se activa poniendo un bloque `"vsl"` en el upsell del `config.json` (ver `config.ejemplo.json`, upsell `u1`); a mano, se editan estas cuatro cosas:

| Qué | Dónde | Detalle |
|---|---|---|
| **Embed del player** | entre `<!-- ✏️ VTURB` y `<!-- /VTURB -->` | pegar el código de inserción de VTurb (`vturb-smartplayer` + `<script>`); el generador lo toma de `vsl.embed_html` |
| **`VID`** | script al final | el mismo ID del player (`vid-XXXXXXXX`); `vsl.vid` |
| **`CTA_DELAY_SEC`** | script al final | segundos de VIDEO VISTO hasta que aparece el botón; `vsl.cta_delay_seg`. Mirar el video, anotar el segundo exacto en que dice el precio y ponerlo (ej. 259) |
| **`MEMO`** | script al final | una clave distinta por página (`oto1`, `oto2`, `oto3`): si la persona recarga después de haber visto el video, el botón ya está; `vsl.memo` |

Cómo funciona: VTurb destapa el elemento `.oto-vt-gate-1` a los `CTA_DELAY_SEC` segundos de video; el script de la página lo vigila y muestra el botón, el precio y las garantías. Mientras tanto se ve «Sigue mirando para desbloquear tu acceso».
- **Respaldo:** si VTurb no da señal en 15 s (`FALLBACK_SI_NO_CARGA`), el botón sale por reloj a los `CTA_DELAY_SEC` segundos desde que cargó la página. Así una caída del player no esconde el botón para siempre.
- **Para probar la página** sin esperar: `CTA_DELAY_SEC = 0` muestra el botón al instante. **Volverlo al número real antes de publicar** (el generador avisa si queda en 0).
- Precio con `{price}` y tachado fijo (el «valor total»), garantías y botón «No» como en `03`. Los tokens son los mismos.
- El titular de la plantilla es de «espera, estamos creando tu cuenta»: reescribirlo con los puntos 1-2 del guion (felicitar + el «pero»), diciendo que esta página aparece una sola vez.

## El guion del video (8 puntos, con tiempos)
Se pide a la IA un guion «listo para pegar en un generador de voz», en el idioma del mercado, de ~8 minutos de lectura que se aceleran a 5-6.
| # | Punto | Tiempo aprox. |
|---|---|---|
| 1 | Felicitar y tranquilizar: la compra está hecha, el material llega en el plazo prometido | 0:00-0:25 |
| 2 | Validar lo comprado y presentar el «pero»: el problema oculto que aparece al usarlo | 0:25-1:15 |
| 3 | La solución con nombre propio y su **mecanismo real** (por qué funciona; nada de pseudo-ciencia) | 1:15-2:45 |
| 4 | Escasez honesta («no se vende en la página principal; esta pantalla no vuelve») | 2:45-3:10 |
| 5 | Qué incluye, con números exactos + el regalo secreto | 3:10-4:30 |
| 6 | Ancla y precio: **el segundo en que lo dice es el `CTA_DELAY_SEC`** | 4:30-5:00 |
| 7 | Garantía igual a la del checkout | 5:00-5:30 |
| 8 | Llamado a la acción de una sola vez: un toque, sin reinsertar la tarjeta | 5:30-6:00 |

Reglas: el mecanismo del punto 3 tiene que existir de verdad en el PDF; precio y garantía deben coincidir con la pantalla; ni cuentas regresivas falsas ni denuncias inventadas.

## Producción paso a paso
1. **Diseñar los upsells** y **producir los entregables** antes de grabar nada (`02`).
2. **Guion** con el prompt de 8 puntos (pegarle oferta, avatar y el contenido real del PDF).
3. **Audio:** generador de voz (ElevenLabs u otro), una voz fija por marca. Revisar pronunciación de nombres propios y cifras.
4. **Avatar en video:** una foto generada en 9:16 con la cara en el tercio superior y espacio libre abajo; configurar el proyecto en vertical ANTES de generar (HeyGen u otro); una escena por tramo de audio. Preferir movimiento estable: en vertical la cara ocupa mucho espacio y el movimiento exagerado delata la IA.
5. **Edición mínima** (CapCut o similar): cortar silencios, acelerar 1,2-1,4×, un B-roll cada 3-5 s para sostener la atención, y **subtítulos a la altura de las manos (62-68 % del alto)**.
6. **Alojar** en un player con barra de progreso ficticia y «retomar reproducción» (VTurb) u otro (Panda Video, Bunny Stream); copiar el embed.
7. **Cargar** la pantalla como cualquier otra (modo «HTML propio», `05`) y recorrer el demo.
8. Repetir para el U2 y el U3 (un video por upsell; `MEMO` y `VID` distintos).

## Europa: aviso por IA
Desde el 2-ago-2026 el artículo 50 de la Ley de IA de la UE exige que un avatar generado con IA que habla a cámara lleve un **cartel visible dentro del video** («contenido generado con IA»). El avatar nunca se presenta como un cliente real, siempre como quien explica la oferta. Verificar la norma local de cada país antes de lanzar.

## Entrega vs. video
El mail de entrega sale al pagar y no se demora: parte de los compradores lo abre y se va antes de ver el video. Es normal que las vistas superen a las decisiones; por eso se mide aceptación sobre quienes llegan al botón y también sobre las vistas.

## Qué medir
Aceptación del upsell por oferta (meta 20-35 %, piso 15 %), ingreso por visitante, y **video vs. sin video** durante dos semanas cada uno, mismo tráfico y mismo producto. Si el video no mejora el ingreso por visitante, se vuelve a la plantilla de texto.
