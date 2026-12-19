# Formatos de landing — siete estructuras de página de venta, bloque por bloque

Siete estructuras de página de venta descritas bloque por bloque, más los requisitos de diseño y
los criterios de mockups que las acompañan. Se usan en la **Fase 4** cuando la página del
competidor no sirve como molde de estructura. Los formatos 1 a 5 (§ 3) son estructuras de uso
general; los formatos 6 y 7 (§ 3 bis) son más específicos y traen mecánicas propias.

> 👀 **Preview:** cada formato tiene su página demo y su captura larga en
> `metodo/preview-formatos/` (abrí `preview-formatos.html`; capturas en `largas/formato-N.jpg`).
> Al recomendar un formato junto al Gate 3, mostrá la captura del recomendado y la de la alternativa.

---

## 0. Cuándo se usa

| El molde | Estructura de la página |
|---|---|
| Competidor con buena página (se ve cuidada y actual) | **Se calca la suya**, sección por sección. Este archivo no se usa |
| Competidor con página mala (plantilla vieja de marketplace, página genérica de constructor) o **sin landing** (vende por WhatsApp / Messenger) | **Uno de estos formatos**, con la comunicación del competidor volcada adentro: mismos dolores, deseos, promesas y argumentos; cambia el armado y la estética |
| Producto sin molde (fórmula propia) | El orden de la skill (14 secciones, SKILL.md Fase 4) o uno de estos formatos |

**La comunicación siempre sale del competidor y del core offer.** El formato decide solo qué
bloques hay, en qué orden y cómo se ven.

### Cómo se elige

Recomendá **uno** en 2-3 líneas y mostralo junto al **Gate 3** (no es un gate nuevo: el usuario
elige territorio y formato en el mismo paso). Si el candidato es el 3 o el 4, avisalo ya en el
**Gate 2**, porque cambia el stack (el combo se define en el core offer).

| Formato | Para qué producto |
|---|---|
| **1 · Simple con carrusel** | Un solo producto cuyo resultado se muestra en imágenes (14 bloques) |
| **2 · Simple enriquecido** | Un producto con 3-5 categorías de contenido: recetas por comida, plantillas por uso (10 bloques) |
| **3 · 3X1** | El stack permite 1 principal + 2 de regalo (15 bloques) |
| **4 · 4X1** | Ángulo fuerte de historia, desafío o transformación + combo de 4 (13 bloques) |
| **5 · Estructura completa** | Un solo producto, la más completa y ordenada; también para **reescribir una página que ya existe** (15 bloques) |
| **6 · Biblioteca + kit** | Un producto «grande» en 4-8 volúmenes con interior para mostrar + 4-6 bonos que arman un kit con nombre; el precio se muestra dos veces, contra dos valores de referencia (14 bloques). Avatar que compra con la cabeza: salud, derecho, técnicos, idiomas, exámenes |
| **7 · Pack de fichas por colecciones** | Muchas piezas iguales (fichas, láminas, plantillas: 60 a 300) en 8-15 colecciones + 5-7 bonos con precio propio; se vende mostrando una pieza por dentro, parte por parte (15 bloques + barra fija de compra). Avatar profesional o estudiante que consulta el material mientras trabaja: estética, salud, educación, legal, oficios de escritorio |

---

## 1. Reglas de la skill que valen en cualquier formato

Si la descripción de un bloque (§ 3, § 3 bis, § 4 o § 5) choca con esta tabla, manda la tabla.

| Tema | Regla |
|---|---|
| De dónde salen los datos | De la autopsia (Fase 1) y del core offer de 15 secciones (Fase 2). No se hace una investigación ni una ficha aparte para el formato |
| Cantidad de dolores, beneficios y bonos | La da el core offer. Si el bloque pide 5 y la oferta tiene 4 o 6, manda la oferta |
| Precio de referencia (el tachado) | Sale del ratio de la familia de mercado (`metodo/precios-por-mercado.md`): 2,8 Oeste · 8,1 Centro · 12,6 Este, con la suma exacta |
| Copy | Se escribe con `metodo/copy-de-landing.md` (H1, subtítulo, CTAs «Sí, quiero + el deseo»); la comunicación es la del competidor y la del core offer |
| Paleta y tipografía | Salen del brandbook (Gate 3). Con molde visual, el sistema es el del molde; el serif editorial del § 4 vale solo para productos sin molde |
| Publicación | Como dice `metodo/landing-shopify.md`: Shopify con bloques Custom Liquid y CSS scopeado, o modo HTML. Los botones de compra van al checkout externo del usuario |
| Imágenes | Salen de `metodo/imagenes.md` con los prompts del brandbook § 6. Ningún hueco de imagen llega a publicarse |
| Cómo lo recibe | Se anuncia como **«acceso inmediato»**, nunca con plazo |
| Garantía | La del core offer (días y condición), con el mismo texto en toda la página |
| Testimonios, urgencia, contador, reseñas | La regla única de SKILL.md, Fase 5 («Testimonios y urgencia») |
| Palabras | Nunca «pagar» ni «pago» en nada visible; nunca «compra» en un botón |
| Medios de cobro | Con ícono de color y nombre, sin logos reales; solo los que acepta de verdad el checkout del usuario |
| Pantalla | Mobile primero; cero scroll horizontal |

## 2. Lo que cada formato le pide al core offer

Antes de escribir el HTML, sacá esto del core offer (y si falta, decilo en el chat, no lo inventes):

- **Formatos 1 a 4:** 4 números ciertos para la barra de stats (recursos, módulos, categorías, bonos, días de garantía).
- **Formato 5:** la promesa **con un número adentro** (una promesa sin número se lee como un slogan);
  la descripción de dos líneas; los 4 ítems de confianza (acceso inmediato, acceso seguro, incluye
  bonos, garantía), con el mismo texto en toda la página; el precio de referencia.
- **Formatos 3 y 4:** los 3 o 4 productos del combo, cada uno con su contenido.
- **Formato 6:** la lista completa está en su ficha (§ 3 bis, «Lo que le pide al core offer»): promesa en
  cuatro piezas, 4-8 volúmenes con sus páginas, el kit con nombre propio y ruta de verbos, las dos
  cuentas de precio que cierran, autor o firma y 4 números.
- **Formato 7:** la lista completa está en su ficha (§ 3 bis): la unidad con nombre y la cuenta que cierra
  (piezas × colecciones), **la estructura interna de la pieza en 5 partes** y el rasgo común a todas,
  6 dolores en primera persona, 3 perfiles, 3 pasos, una muestra legible por colección, 5-7 bonos con
  valor individual, 3 mini-diálogos de uso y la garantía con su condición exacta.
- **Todos:** cada bono con título corto, una línea y su precio individual (se muestra tachado, «hoy gratis»).

---

## 3. Los formatos 1 a 5

En los cinco, «la oferta» y «la urgencia de la oferta» son las del core offer: si el core offer no
trae urgencia, el bloque va sin ella. Donde un bloque pide una imagen, mientras se arma la página
va un comentario de trabajo (§ 4) que se reemplaza antes de publicar.

### FORMATO 1 — SIMPLE CON CARRUSEL

Un solo producto cuyo resultado se puede enseñar en imágenes. La página completa son 14 bloques,
en este orden:

1. **Hero.** Titular con la promesa central, subtítulo, botón, la urgencia de la oferta (si existe) y el mockup del producto.
2. **Stats.** Pegada al hero, justo debajo del mockup: una barra con 4 cifras concretas de la oferta
   (cantidad de recursos, módulos, categorías, bonos…), cada una con su rótulo debajo. Es la primera
   señal de volumen: se ve «acá hay mucho» antes de cualquier explicación.
3. **Pilares en tarjetas numeradas.** Justo debajo de las stats. Tres tarjetas en una misma fila
   (grilla de 3 columnas) que **también en el celular quedan lado a lado**, nunca una arriba de la
   otra; por eso la letra y el relleno interno de cada tarjeta son compactos, para que el texto
   quepa sin apretarse. Cada tarjeta lleva: un número de dos cifras dentro de un círculo o insignia
   (01, 02, 03), una comilla decorativa en la esquina de arriba a la derecha, un título breve en
   negrita, debajo un subtítulo de 2-3 palabras, una frase de 1-2 renglones que explica el pilar y,
   al pie, tres puntitos decorativos. El contenido cuenta por qué el producto funciona o cómo se
   usa, escrito para ese nicho puntual; si sirve para cualquier producto, está mal.
4. **Dolores.** Lista de chequeo con los 5 dolores, en tono empático y con detalle concreto (nada que
   pueda decirse de cualquier persona). Cada renglón con borde izquierdo rojo o terracota y una marca ✕. Sin emojis.
5. **Galería visual.** Sección que muestra el contenido o el producto; cada lugar de imagen queda
   señalado con claridad, porque las imágenes se generan por separado.
6. **Beneficios.** Los 5 beneficios (el punto de llegada del cliente), cada renglón con borde
   izquierdo verde y una marca ✓. Es una sección aparte de los dolores: no se mezclan.
7. **Carrusel de imágenes.** Entre beneficios y contenido. Una tira horizontal que se desliza con el
   dedo (scroll-snap de CSS, sin JavaScript de terceros) con 4 lugares de imagen para distintos
   resultados o variantes del producto terminado, y uno más para un detalle en primer plano.
8. **Contenido.** Qué trae exactamente, punto por punto, con íconos o tildes.
9. **Oferta.** Todo en un mismo bloque y con este orden interno: (a) una tarjeta-mockup del producto,
   armada como una ficha de tienda en chico: imagen + título + precio de referencia tachado + precio
   final; (b) los medios de cobro que el checkout del usuario acepta de verdad (si no los sabés,
   preguntá): no se dibujan los logos de las marcas, que son registradas; va un ícono o punto del
   color de cada una + su nombre escrito; (c) la garantía, destacada; (d) la urgencia de la oferta
   si existe, el precio tachado con el precio final y el botón principal. Este bloque entero va
   **antes** de los bonos, nunca después.
10. **Bonos.** El título no puede ser un rótulo seco del tipo «Bonos incluidos». Va una frase que
    explique el regalo (por ejemplo «Nos importa que lo aproveches de punta a punta») y una bajada
    que cuente cuántos se suman hoy sin costo. Una tarjeta por bono: imagen o mockup a la izquierda;
    a la derecha, nombre, dos renglones de qué aporta, el valor que tendría por separado (tachado, en
    rojo) y la etiqueta verde «Hoy gratis».
11. **Testimonios.** Según la regla de testimonios de SKILL.md (Fase 5). Cada uno toca un dolor o un beneficio
    distinto. Mientras no haya ninguno, el bloque queda dentro de un comentario HTML
    (`<!-- TESTIMONIOS: activar cuando los haya -->`) y no se ve en la página.
12. **Garantía.** Bloque propio, aunque la oferta ya la haya nombrado.
13. **FAQ.** De 6 a 8 preguntas en un acordeón que se abre y se cierra (`<details>` / `<summary>`,
    HTML puro, nada externo). Se combinan dudas de logística («¿por dónde me llega?») con objeciones
    («¿me sirve si recién empiezo?»).
14. **Cierre.** Último botón, con la promesa recordada en una línea.

### FORMATO 2 — SIMPLE ENRIQUECIDO

Pensado para un producto cuyo contenido se reparte en varias categorías (recetas según la comida
del día, plantillas según el uso). Son 10 bloques, en este orden:

1. **Barra superior.** Una franja delgada por encima de toda la página, con la oferta y, solo si es cierta, su urgencia.
2. **Hero.** Titular con la promesa central y subtítulo; el mockup del producto en grande; debajo,
   4 íconos de confianza de lectura rápida (acceso inmediato, contenido actualizado, formato listo
   para usar, pensado para vender o crear…: se ajustan a cada producto).
3. **Dolores.** Con un encabezado del estilo «¿Te suena esto?». Lista con los 5 dolores; en lugar de
   una cruz, cada renglón lleva una flecha dentro de un círculo (➜). Tono cercano y empático.
4. **Galerías por categoría.** En vez de una única galería general, una sección por cada categoría o
   módulo del core offer (3 como mínimo, 5 como máximo). Cada una con su título y una grilla de 3-4
   lugares de imagen con contenido de esa categoría en particular.
5. **Beneficios.** Con un encabezado del estilo «Esto es lo que vas a conseguir». Los 5 beneficios,
   cada uno con un ícono ilustrativo (no alcanza con un tilde) + título breve + una frase corta.
6. **Oferta.** Dos columnas que en el celular pasan a ir una sobre otra: (a) tarjeta con el mockup
   del producto + título + precio tachado y precio final; (b) tarjeta con la urgencia de la oferta,
   si existe, + botón. Por debajo, los medios de cobro que acepta de verdad el checkout del usuario
   (íconos con el color de cada marca, sin logos) y, separada, una píldora con la garantía.
7. **Bonos.** Título del estilo «Y además, hoy te llevás estos regalos» (nunca el rótulo seco).
   Entre 5 y 7 bonos en tarjetas que van turnando el lado de la imagen (izquierda, derecha,
   izquierda…), cada una con título + descripción + precio tachado. La sección termina con una
   píldora destacada que diga que todo eso hoy viene incluido sin costo.
8. **Testimonios.** Como en el formato 1, según la regla de testimonios de SKILL.md (Fase 5), cada uno sobre un dolor o
   beneficio distinto; sin testimonios, el bloque queda comentado en el HTML.
9. **Preguntas frecuentes.** Siete u ocho, plegables (`<details>` / `<summary>`): mitad dudas
   prácticas de entrega, mitad frenos para decidir.
10. **Garantía + cierre.** Píldora de garantía y el último botón.

### FORMATO 3 — 3X1

Para cuando se puede armar un combo de 3 productos emparentados: 1 principal + 2 de regalo. Exige
que el core offer defina los **tres** productos, cada uno con su contenido o sus módulos (por eso
se avisa en el Gate 2). Son 15 bloques, en este orden:

1. **Barra superior.** Por encima de toda la página, con la oferta y, solo si es cierta, su urgencia.
2. **Hero.** Sobre el mockup de los tres productos (apilados o abiertos en abanico) van montadas las
   insignias «3X1» y «+2 GRATIS». Además: titular; 3-4 características en viñetas con tilde; caja de
   precio (valor anterior tachado, precio de hoy y cuánto por ciento se ahorra); el botón; y, debajo,
   un renglón que tranquiliza (acceso inmediato + garantía).
3. **Cifras.** Franja con cuatro números del producto, pegada bajo el hero.
4. **Dolores con imagen.** Dos columnas: en una, la imagen que ilustra la situación de dolor; en la
   otra, la lista con los 5 dolores. En el celular: imagen arriba, lista abajo.
5. **Desglose del combo.** Con un encabezado del estilo «Tres al precio de uno · 2 van de regalo».
   Tres tarjetas, una por producto (el principal y los dos de regalo), cada una con imagen chica +
   nombre + 3-4 viñetas de lo que trae. Al pie del bloque, una única pregunta frecuente en línea
   («¿Por dónde me llega?») y el botón.
6. **Pilares con imagen.** Tres tarjetas encabezadas por una ilustración (no por un número), cada
   una con un título corto y dos renglones: las tres razones, capacidades o resultados más fuertes del producto.
7. **La promesa.** Imagen + texto: una promesa de marca de 2-3 renglones y una lista de 2-3 compromisos concretos.
8. **Qué vas a lograr.** Lista de chequeo a dos columnas (4-6 ítems) junto a una imagen del producto.
9. **Para quién es.** Grilla de 4-5 íconos de público (a quién le sirve, a quién se le puede regalar) y una línea de remate debajo.
10. **Tabla comparativa.** Con un título del estilo «Por qué esto no es [la categoría genérica del
    producto]». Dos columnas (la oferta frente a lo genérico o la competencia), 5-6 filas de
    atributos, con tilde o cruz en cada celda.
11. **Tres números.** Bloque de fondo oscuro con 3 cifras ciertas de la oferta (recursos, bonos, días
    de garantía). Jamás porcentajes de satisfacción sin respaldo.
12. **Testimonios.** Como en el formato 1, según la regla de testimonios de SKILL.md (Fase 5); sin testimonios, el bloque
    queda comentado en el HTML.
13. **Garantía.** Píldora o banner propio.
14. **Botón final.** Bloque de fondo oscuro con el precio y el botón.
15. **FAQ.** Acordeón de 6-8 preguntas.

### FORMATO 4 — 4X1

Para un producto con un ángulo potente de historia, desafío o transformación, cuando además se
puede armar un combo de 4 (1 principal + 3 de regalo). Exige que el core offer defina los
**cuatro** productos (se avisa en el Gate 2). Son 13 bloques, en este orden:

1. **Barra superior.** Queda pegada arriba al hacer scroll (sticky). Lleva la oferta y, únicamente
   si la regla de urgencia de SKILL.md (Fase 5) lo permite, el contador.
2. **Hero.** Insignias «4X1» y «LO RECIBÍS AL INSTANTE»; mockup del combo; titular con el nombre de
   la oferta y, en un renglón, lo que trae; precio tachado y final; acceso inmediato y garantía; y
   un botón en primera persona acorde al copy de la oferta (del tipo «Quiero mi kit»).
3. **Los tres regalos del combo.** Una fila de tarjetas simples: la imagen de cada producto que se suma sin costo y su nombre.
4. **Menú rápido.** Un acordeón de atajos: enlaces internos (`<a href="#seccion">`) hacia cada uno de
   los 4 productos y hacia «¿Qué trae la oferta?», «¿Por dónde me llega?» y «¿Tiene garantía?». Es
   navegación, no contenido.
5. **Bloque narrativo.** Una sección de relato que atrape, a medida del nicho: un desafío por
   resolver, una transformación, una promesa emocional. No se impone un clima (de «misterio», por
   ejemplo) que no le calce al producto. Con imagen ilustrativa y un botón de tono emocional al final.
6. **Dolores.** Pegados al relato: lista con los 5 dolores, empática y concreta. Cada renglón con una
   cruz ✕ dentro de un círculo oscuro (el mismo criterio de color que en los demás formatos). Es
   donde la emoción del relato baja a tierra.
7. **Desglose por producto.** Una subsección por cada uno de los 4 productos: imagen + nombre + 3-4
   características fuertes de ese producto en particular.
8. **Bonos.** Justo después del desglose: 2-3 bonos extra, **distintos** de los 3 productos de regalo
   del combo. Tarjetas con la imagen una vez a la izquierda y otra a la derecha; en cada una, nombre,
   qué aporta, el valor por separado tachado y «Hoy gratis» en verde.
9. **Cómo funciona.** Del primer acceso al resultado en 3 o 4 pasos, cada uno con su número y un
   ícono, aplicados al producto principal.
10. **Testimonios.** Como en el formato 1, según la regla de testimonios de SKILL.md (Fase 5); sin testimonios, el bloque
    queda comentado en el HTML.
11. **Garantía.** Banner propio, separado de todo lo demás.
12. **Botón.** El llamado a la acción principal.
13. **FAQ.** Acordeón de 6-8 preguntas.

### FORMATO 5 — ESTRUCTURA COMPLETA

Para un solo producto, cuando se busca la estructura más completa y prolija de las cinco. Los 15
bloques siguen el camino mental de quien decide: primero reconoce que tiene un problema, después
ve que existe una salida, después se convence de que a él también le va a servir, y solo entonces
mira el precio. **Cambiar el orden rompe ese camino.** Es también el formato para rehacer una
página que ya existe. Los 15 bloques, en este orden exacto:

1. **Barra superior.** Franja delgada pegada arriba de toda la página, en el color de acento, con el
   texto desplazándose solo hacia la **izquierda**, en bucle sin fin (la misma técnica de CSS que la
   galería del bloque 7). Adentro, cuatro o cinco avisos breves en mayúsculas, separados por un
   símbolo pequeño: el descuento, cuántos bonos van gratis, acceso inmediato, la garantía y acceso
   seguro. Una vuelta completa dura entre 25 y 30 segundos.
2. **Promesa.** Arriba de todo el contenido, justo bajo la barra: la promesa con su número, en el
   tamaño más grande de la página.
3. **Descripción breve.** Un par de renglones debajo que aclaran qué es, en concreto, lo que se compra.
4. **Imagen principal.** El producto en grande: su mockup o una persona usándolo.
5. **Los 4 ítems de confianza.** Cuatro pastillas de bordes totalmente redondeados (forma de
   píldora), pequeñas y livianas, cada una con un ícono chico dentro de un círculo + un texto breve:
   acceso inmediato, acceso seguro, incluye bonos, garantía. Ni cuadrados ni grilla rígida: se leen
   como etiquetas finas, no como botones. En el celular pueden ocupar dos filas. **El texto es
   idéntico en toda la página**: si acá dice «Garantía de N días», en cada otro lugar dice «Garantía
   de N días», nunca «N días» a secas.
6. **Dolores.** Los 5 dolores como renglones de lista, con ícono y borde izquierdo rojo o terracota.
   Empáticos y concretos. Sin emojis.
7. **Galería en movimiento.** Entre dolores y beneficios. **Dos** tiras horizontales de imágenes
   cuadradas con esquinas muy redondeadas que se desplazan solas, en bucle sin fin y en sentidos
   **contrarios**: la superior hacia la izquierda, la inferior hacia la derecha. Solo CSS (animación
   de `translateX` con el contenido duplicado, para que el bucle no pegue un salto), sin librerías.
   Lenta: entre 40 y 50 segundos por vuelta. La tira de arriba muestra el producto terminado o el
   resultado que la persona va a conseguir; la de abajo, el producto **por dentro** (capturas de su
   interior), de modo que mientras lee va viendo qué recibe. Con `prefers-reduced-motion` activo, la
   animación se detiene.
8. **Beneficios.** Cinco renglones, cada uno marcado con un tilde y una línea verde a la izquierda.
   Van en su propia sección, lejos de los dolores: nunca en la misma lista.
9. **Qué incluye.** El detalle completo de lo que recibe. Cada pieza es una tarjeta con una
   **miniatura** al costado que muestra esa pieza por dentro (una imagen de esa parte del producto,
   no un ícono), más el número, el título y un renglón de descripción. La persona no lee una lista:
   ve lo que se lleva, y tiene que sentirse mucho.
10. **Oferta.** Un solo bloque, con este orden interno: (a) tarjeta de producto al modo de una ficha
    de tienda en chico: imagen + título + precio de referencia **tachado en rojo** + precio final;
    (b) la urgencia de la oferta, si existe; (c) el botón principal.
11. **Garantía y acceso seguro.** Bloque propio con la garantía (días y condición) y los medios de
    cobro que acepta de verdad el checkout del usuario, cada uno con un ícono o punto del color de
    su marca (ni logos, que son marcas registradas, ni solo texto).
12. **Bonos.** El título no puede ser el rótulo seco «Bonos incluidos». Antes de las tarjetas va una
    frase que justifique el regalo (del tipo «Para que no te falte nada, hoy se suman [N] bonos sin
    costo»), y esa frase va **grande**, en la tipografía de los titulares, dentro de un recuadro
    propio de fondo suave: es protagonista del bloque, no una bajada menor. Debajo, una tarjeta por
    bono en **zigzag**: la imagen del primero a un lado, la del segundo al otro, y así sucesivamente;
    el texto se alinea del lado contrario a la imagen. En el celular se apilan todas iguales. Cada
    tarjeta lleva su mockup, el número de bono, el nombre, dos renglones de qué aporta, el valor por
    separado tachado en rojo y «HOY GRATIS» en verde. Cierra la sección la suma del valor de los
    bonos, con la aclaración de que hoy no se cobra.
13. **Testimonios.** Siempre **después** de los bonos, nunca antes, y según la regla de testimonios de SKILL.md (Fase 5):
    de 4 a 6, en un carrusel horizontal con scroll-snap (CSS puro). En cada tarjeta, arriba la foto a
    todo el ancho (si la hay); en el medio, la cita entre comillas angulares « », en cursiva y con la
    tipografía de los titulares; abajo, una raya larga en el color de acento con el nombre (— Lucía)
    y, más chica, la ciudad. Sin testimonios, el bloque queda comentado en el HTML
    (`<!-- TESTIMONIOS: activar cuando los haya -->`).
14. **Preguntas frecuentes.** De 6 a 8 en acordeón (`<details>` / `<summary>`, HTML puro). Logística
    («¿por dónde me llega?») junto a objeciones («¿me sirve si recién empiezo?», «¿qué pasa si a mí
    no me resulta?»).
15. **Cierre.** Se repite la promesa y, debajo, otra vez la ficha del producto (imagen, nombre,
    precio anterior tachado y precio de hoy) con el botón final.

Diseño propio de este formato, además de lo general del § 4:

- Detrás de la promesa, un degradé cálido: arranca con el color de acento arriba y se desvanece
  hacia abajo hasta perderse en el fondo, sin ningún borde visible.
- Esquinas redondeadas y amplias en todo: tarjetas, imágenes, botones, pastillas. Ninguna esquina en ángulo recto.

---

## 3 bis. Formatos 6 y 7

Se eligen y se usan igual que los cinco de arriba: la comunicación sale del competidor y del core
offer; el formato decide bloques, orden y mecánicas. El § 1 y el § 4 valen también para estos; lo
propio de cada uno está en su apartado «Reglas de la skill en este formato».

### FORMATO 6 — BIBLIOTECA POR VOLÚMENES + KIT DE REGALO (doble oferta)

**Para qué sirve / cuándo elegirlo:** un solo producto «grande» que se parte en 4 a 8 volúmenes o
módulos con un mismo método, cuyas páginas interiores se pueden mostrar, más 4 a 6 bonos que juntos
arman un kit con nombre propio (cada bono resuelve un momento donde el cliente se traba). Calza con
un avatar profesional o estudiante que compra con la cabeza (salud, derecho, oficios técnicos,
idiomas, exámenes), tono sobrio de editorial y ticket bajo. **No lo uses** si el producto no tiene
interior para mostrar (menos de ~12 páginas buenas), si el stack es un combo de 3 o 4 productos
(formatos 3 y 4), si el ángulo es de historia o transformación emocional (formato 4) o si la oferta
no tiene bonos: sin kit, la segunda oferta queda vacía y conviene el formato 5.

**Bloques, en orden** (cada uno: qué lleva · para qué está · ejemplo genérico):

1. **BARRA SUPERIOR** · franja fina, estática (no queda fija, no corre, sin contador), en el tono más oscuro de la paleta; una sola línea centrada: en negrita de acento la oferta («N volúmenes + el Kit gratis») y, tras un punto medio, «acceso inmediato» · resume la oferta entera antes del titular · ejemplo: «6 volúmenes + el Kit [Nombre] gratis · Acceso inmediato».
2. **HERO** · fondo oscuro con degradé radial, todo centrado, sin precio; en este orden: (a) píldora de autor con foto circular de 32 px y dos renglones (rol arriba, nombre y título abajo); (b) H1 en serif con cuatro piezas: el resultado + la vara de comparación + cuándo + sin qué, con el tramo del «cuándo» en cursiva de acento; (c) subtítulo de 2 líneas «de A a B»; (d) mockup principal 1:1 con esquinas redondeadas y borde fino de acento; (e) una línea en color de acento que mete un número («100+ …»); (f) botón que NO va al checkout: es un enlace interno al bloque 4; (g) fila de 4 íconos lineales con 2-3 palabras cada uno (grilla de 4 columnas; el cuarto es la garantía) · promesa, autoridad y producto a la vista, con un primer clic que no compromete · H1: «Resolvé [la tarea] como la resuelve [quien ya la domina], [cuándo], sin [lo que hoy le cuesta]»; botón: «Ver todo lo que trae».
3. **DOLORES + REENCUADRE** · fondo gris claro, columna angosta, alineado a la izquierda: eyebrow en mono + titular + una línea; 5 tarjetas blancas apiladas, cada una con una flecha ➜ roja en círculo rosado y una escena de 1-2 renglones con el núcleo en negrita (escenas, no adjetivos); debajo, un párrafo de reencuadre que saca la culpa y nombra lo que falta («no te falta información, te falta un sistema») y una nota chica con un dato y su fuente. Sin imagen ni botón · que se reconozca en escenas concretas y deje de culparse justo antes de ver el producto · eyebrow: «¿Te suena?»; titular: «Lo que casi nadie del oficio dice en voz alta».
4. **QUÉ HAY ADENTRO, VOLUMEN POR VOLUMEN** (destino del enlace del hero) · fondo blanco; encabezado centrado (eyebrow + titular + una línea que cuenta los volúmenes y dice que comparten un mismo método); después un sub-bloque por volumen: etiqueta en mono «VOLUMEN 0N», título en serif, una línea de qué resuelve y UNA imagen ancha de páginas interiores de ese volumen (2800 × 920, proporción ≈ 3:1), que en celular va a sangre, de borde a borde. Es una imagen fija, no un carrusel (ver la regla de legibilidad más abajo). Sin botón · la abundancia se ve: el producto por dentro antes de hablar de precio · sub-bloque: «Volumen 01 · Fundamentos».
5. **BENEFICIOS** · fondo oscuro; eyebrow de acento + titular con la segunda mitad en cursiva; 5 tarjetas apiladas en un tono apenas más claro, cada una con ícono lineal dentro de un cuadrado redondeado a la izquierda, título en serif (el logro, en infinitivo o imperativo) y una línea. Sin botón · traduce los volúmenes a lo que el cliente va a poder hacer · eyebrow: «Lo que vas a poder hacer»; titular: «Más seguridad en cada caso, con menos esfuerzo».
6. **OFERTA 1: SOLO EL PRODUCTO** (primer botón de checkout) · fondo blanco; eyebrow + titular centrados; el mockup principal repetido, más chico (320 px en celular); tarjeta blanca con sombra que lleva, en orden: etiqueta «lo que te llevás hoy», titular corto con el dolor resuelto, tabla de 2 filas con línea punteada (producto · su valor / actualizaciones · incluidas), caja de precio (valor regular tachado en rojo, precio final enorme en serif, píldora verde «ahorrás X %», línea «una sola vez, sin suscripción»), BOTÓN 1 a todo el ancho, microcopy (por dónde llega y en qué formato), candado + medios de cobro en chips, píldora verde de cierre con la garantía. Todavía no nombra los bonos · cierra ya al que llegó convencido, con el precio comparado solo contra el producto · eyebrow: «Tu acceso»; tarjeta: «Dejá de cerrar cada caso con dudas».
7. **KIT DE REGALO: LOS BONOS** · fondo gris claro; etiqueta-píldora dorada en mono «gratis con tu acceso · valor X»; titular «El Kit: de [frase del cliente] a [resultado]»; párrafo que reparte los roles («el producto te da el sistema, el kit las N herramientas para usarlo»); fila de chips en mono unidos por flechas, un verbo por bono en orden de uso; una tarjeta blanca por bono: en celular apiladas con el mockup 1:1 arriba (340 px máx.), en escritorio alternando imagen izquierda / derecha. Cada tarjeta: etiqueta «BONO N · VERBO», título, la traba del cliente entre comillas en cursiva negrita, 1-2 líneas de qué trae, precio individual tachado en rojo + píldora «Gratis». Sin botón entre tarjetas · presenta los bonos como un segundo producto con lógica propia, no como relleno · etiqueta: «Gratis con tu acceso · valor X»; tarjeta: «Bono 1 · Reconocer».
8. **STACK COMPLETO + OFERTA 2** (segundo botón) · dentro de la misma sección que el 7; tarjeta blanca con borde dorado y halo crema: mockup del conjunto (todos los volúmenes + todos los bonos, 290 px en celular), etiqueta «todo lo que te llevás hoy», titular; lista de valor: fila principal (producto + bajada · su valor), caja crema «El Kit / tu regalo por sumarte hoy» con cinta «Gratis», una fila por bono con su valor tachado y la fila «valor del kit X → 0» en verde, fila «actualizaciones · incluidas», fila «valor total» tachado; caja de precio («hoy te llevás todo por» + el MISMO precio + píldora «X % OFF» calculada contra el valor total + «una sola vez»); una línea de urgencia de situación con ⏱ (un evento del calendario del avatar, no un reloj); BOTÓN 2 a todo el ancho; microcopy · el mismo número, ahora contra el valor total: convierte al que no tocó el primer botón · etiqueta: «Todo lo que te llevás hoy»; titular: «Tu sistema completo, de la primera duda al resultado».
9. **AUTOR + 4 NÚMEROS** · fondo blanco; eyebrow centrado; foto 1:1 (260 px máx. en celular; en escritorio a la izquierda del texto), nombre en serif, rol en color de acento, 3 viñetas con ✓ dorado, 2 párrafos (su idea central y por qué armó el material); debajo, grilla de 4 números (2 × 2 en celular) en tarjetas oscuras con la cifra dorada en serif; frase de cierre en cursiva centrada. Sin botón · le pone una persona y cifras a lo que ya se vio, después del precio · eyebrow: «Quién está detrás»; números: «6 volúmenes digitales» · «5 bonos del Kit» · «100 casos de práctica» · «4 áreas».
10. **TESTIMONIOS** · fondo gris claro; eyebrow + titular; carrusel horizontal de 6 tarjetas blancas (cada una ocupa el 84 % del ancho, así asoma la siguiente): texto entre comillas de 3-4 renglones, círculo oscuro con iniciales (sin foto), nombre y rol. Sin estrellas ni ciudad. Debajo, la pista «deslizá para ver más →». Sin botón · prueba social de pares del mismo oficio, cada una sobre un dolor distinto · eyebrow: «Lo que dicen los primeros lectores».
11. **FAQ** · fondo blanco, columna angosta; eyebrow + titular; 8 preguntas en acordeón, cerradas, con un «+» dorado que gira al abrir; respuestas de 1-2 renglones. Reparto: 2 de logística (cómo llega, formato), 3 objeciones (una de ellas descalifica a quien no lo necesita), 1 «qué es el kit», 1 certificado, 1 autor. Sin botón · saca las últimas dudas sin vender de más: decir para quién no es da confianza · titular: «Todo lo que te puede estar dando vueltas»; primera pregunta: «¿Cómo lo recibo?».
12. **GARANTÍA** · bloque dedicado entre el FAQ y el cierre: sello + titular + la condición, con los días del core offer · saca el riesgo justo antes del último botón. (No cuenta entre los 13 del formato: es la regla de garantía de la skill aplicada acá.)
13. **CIERRE** (tercer botón) · fondo oscuro con degradé, centrado; titular grande de dos frases («Dejá de X. Empezá a Y.», la segunda en cursiva de acento); una línea que pinta la próxima vez que le pase la situación; precio en línea (valor de referencia tachado en rojo + precio final en serif blanco); BOTÓN 3 centrado (no a todo el ancho); microcopy de 3 ítems separados por punto medio · última pasada: la promesa en una línea y el precio a la vista.
14. **FOOTER** · el fondo más oscuro; 3 renglones chicos: nombre + qué es en una línea; aviso de uso educativo («no reemplaza la formación, la supervisión ni el criterio profesional»); la garantía en una sola línea. Sin links, sin logos · cubre lo legal sin distraer.

**Mecánicas:**
- **Cuenta regresiva:** no tiene. **Barra fija:** no tiene (ni la de arriba ni un botón flotante). **Animaciones propias:** ninguna en loop; solo el hover del botón, el giro del «+» del FAQ y el scroll suave del enlace interno. La aparición progresiva del § 4 vale igual que en los otros formatos.
- **Carruseles:** uno solo, el de testimonios, en CSS puro (`overflow-x` + `scroll-snap`, tarjeta de `min(340px, 84%)`). Las tiras de los volúmenes son imágenes fijas.
- **Acordeón:** solo el FAQ, con `<details>/<summary>`.
- **Precio, tres veces y cada vez contra otro valor de referencia:** (1) oferta 1: valor regular del producto tachado en rojo → precio enorme + píldora verde «ahorrás X %»; (2) oferta 2: lista de valor con cada bono tachado, «valor del kit X → 0», valor total tachado → el mismo precio + píldora «X % OFF»; (3) cierre: valor tachado + precio en una línea. No aparece en el hero ni en la barra.
- **Botones:** 4 en total. 1 enlace interno en el hero («ver todo lo que trae», baja al bloque 4) + 3 de checkout, los tres al mismo link: fin del bloque 6, fin del bloque 8 y cierre. Ningún botón en dolores, volúmenes, beneficios, bonos, autor, testimonios ni FAQ. El primer botón de checkout llega recién después de dolores → interior → beneficios.
- **Urgencia:** solo de marco («hoy» en las dos ofertas) y de situación (la línea con ⏱ del bloque 8). Sin escasez, sin fecha, sin cupos.
- **Ritmo de fondos:** oscuro (barra + hero) → gris claro (dolores) → blanco (volúmenes) → oscuro (beneficios) → blanco (oferta 1) → gris claro (kit + stack) → blanco (autor) → gris claro (testimonios) → blanco (FAQ y garantía) → oscuro (cierre) → el más oscuro (footer). Los tres tramos oscuros son promesa, beneficios y cierre.
- **Sistema visual de referencia** (el tuyo sale del Gate 3): un color base en 3 tonos (por ejemplo, un azul marino) + dorado/crema de acento + un tono medio para eyebrows y cursivas sobre claro; rojo solo para lo tachado y las flechas de dolor, verde solo para ahorro. Titulares en serif con un tramo en cursiva de color, cuerpo en sans, eyebrows y etiquetas en monoespaciada mayúscula con tracking. Columna de 760 px para texto y 1080 px para grillas.

**Lo que le pide al core offer:**
- La promesa en cuatro piezas (resultado · vara de comparación · cuándo · sin qué), el subtítulo «de A a B» y una línea con un número para debajo del mockup.
- La línea de la barra: cantidad de volúmenes + nombre del kit.
- 4 ítems de confianza de 2-3 palabras (acceso inmediato, formato o dispositivo, «1 método, N áreas», garantía).
- 5 dolores escritos como escenas, la frase de reencuadre («no te falta X, te falta Y») y, si existe, un dato con fuente verificable.
- De 4 a 8 volúmenes: número, título, una línea de qué resuelve y las páginas interiores que se muestran de cada uno; el método común y cuántos pasos tiene.
- 5 beneficios (título de logro + una línea).
- Precio final, valor regular del producto y % de ahorro; valor individual de cada bono, suma del kit, valor total y % sobre el total (las dos cuentas tienen que cerrar).
- El kit: nombre propio, una ruta de verbos (uno por bono, en orden de uso) y, por bono: título, la traba del cliente en sus palabras, 1-2 líneas y valor.
- Una línea de urgencia de situación: el evento del calendario del avatar donde lo va a usar.
- Autor o firma: nombre, rol, 3 viñetas, 2 párrafos y foto; 4 números ciertos de la oferta (volúmenes, bonos, casos o recursos, áreas).
- 6 testimonios según la regla de la skill.
- 8 preguntas: 2 de logística, 3 objeciones (una que diga para quién no es), 1 sobre el kit, 1 sobre certificado, 1 sobre el autor.
- Garantía (días y condición), aviso legal del footer, medios de cobro que acepta de verdad el checkout y formato de entrega.

**Imágenes que pide:** 14 archivos con 6 volúmenes y 5 bonos (16 apariciones).
- **1 mockup principal** 1:1 (1200 × 1200), usado 2 veces (hero y oferta 1): el producto como libro de tapa dura + tablet + celular con vistas del interior, sobre fondo oscuro de la paleta, **sin persona** y sin escena de vida cotidiana (al revés del mockup principal del § 5).
- **1 tira de páginas interiores por volumen**, 2800 × 920 (≈ 3:1), con 2-3 páginas del volumen en tarjetas oscuras con su título.
- **1 mockup por bono**, 1:1 (1200 × 1200): tablet, celular o cuaderno con la portada de ESE bono, fondo oscuro de la misma familia.
- **1 mockup del conjunto** 1:1: todos los volúmenes en fila + los dispositivos de los bonos.
- **1 foto del autor**, vertical (800 × 1433), recortada a 1:1 en su bloque y reutilizada como avatar de 32 px en el hero.
- **0 fotos de testimonios** (círculo con iniciales), **0 logos de medios de cobro**. El sello de garantía se hace en CSS. Íconos: 10 SVG lineales inline (4 de confianza, 5 de beneficios, 1 candado).

**Reglas de la skill en este formato:**
- **Palabras:** las cajas de precio dicen «Una sola vez. Sin suscripción.», el candado dice «Acceso seguro» y ninguna respuesta del FAQ usa «pago». Botones con la fórmula de `metodo/copy-de-landing.md` («Sí, quiero + el deseo»).
- **«Acceso inmediato», siempre:** en la barra, el hero y los microcopys. No se promete con reloj («te llega en un minuto y lo usás esta noche») ni con plazo.
- **Medios de cobro:** ícono o punto de color + nombre genérico, sin logos y solo los que acepta de verdad el checkout del usuario, bajo el rótulo «Aceptamos».
- **Publicación:** `metodo/landing-shopify.md` (bloques Custom Liquid con CSS scopeado, o modo HTML) + el checkout externo del usuario. Sin fuentes ni scripts de terceros que no pida ese método; el sistema visual sale del Gate 3.
- **Una sola moneda** en toda la página, y valores de referencia por la familia de mercado con la suma exacta (`metodo/precios-por-mercado.md`).
- **Garantía:** bloque dedicado (sello + titular + condición) entre el FAQ y el cierre, más el cuarto ítem de confianza del hero y la píldora de la oferta 1, con los días del core offer y el mismo texto en todos lados.
- **Testimonios:** la regla de la skill (SKILL.md Fase 5), en carrusel.
- **Autor:** el bloque 9 se llena con lo que diga el core offer. Un título habilitante (médico, abogado, psicólogo) no se inventa: lo decide el usuario.
- **Dato con fuente:** verificalo en la fuente antes de publicarlo; sin verificar, el bloque 3 va sin la nota.
- **Cada oferta promete solo lo que entrega:** «actualizaciones futuras gratis» va solo si el core offer lo entrega.
- **Legibilidad de las tiras:** cada tira de volumen tiene que leerse en celular (una tira 3:1 a sangre queda de unos 390 × 128 px: se ve, no se lee). Usá 2-3 páginas por tira o un carrusel scroll-snap, y proofreá cada imagen (`metodo/imagenes.md`); en un mercado nuevo la bajada no dice «páginas reales».
- **Contador:** este formato no lleva por defecto. Si se usa, según la regla de urgencia de SKILL.md (Fase 5).

### FORMATO 7 — PACK DE FICHAS POR COLECCIONES (anatomía de una ficha + contador)

**Para qué sirve / cuándo elegirlo:** un producto que es **muchas piezas iguales** (fichas, láminas,
plantillas, tarjetas, hojas de trabajo: 60 a 300) que comparten una misma estructura interna y se
ordenan en 8 a 15 colecciones parejas, más 5 a 7 bonos chicos con precio propio. El argumento de
venta no es el volumen sino la **pieza**: se muestra una ficha por dentro, parte por parte, y
después las colecciones con una muestra de cada una. Calza con un avatar profesional o estudiante
que usa el material en el momento de trabajar (consulta rápida, no lectura), nichos donde hay un
límite que cuidar (salud, estética, legal, educación) y tono sobrio, claro, casi institucional.
**No lo uses** si el producto es un libro o curso que se lee de corrido (formato 6), si no hay una
estructura repetida que se pueda señalar con números sobre una pieza, si hay menos de ~8 muestras
legibles para el carrusel, o si la venta depende de testimonios e historia (formato 4): este
formato no trae testimonios.

**Bloques, en orden** (cada uno: qué lleva · para qué está · ejemplo genérico):

1. **BARRA FIJA + CINTA** · dos franjas pegadas. Arriba, barra **fija** (queda al hacer scroll) en el tono más oscuro: contador + la frase «hasta que termina el precio de lanzamiento» + un botón chico de acento que es un enlace interno a la oferta. Debajo, cinta fina en un tono muy claro con borde inferior, texto oscuro en negrita chica: 3 avisos separados por punto medio (bonos gratis hoy · el rasgo que tienen TODAS las piezas · el formato de uso) · urgencia y resumen de la oferta antes del titular, con una salida directa al precio · botón: «Ver contenido y precio»; cinta: «Hoy, 7 bonos gratis · Todas las fichas traen [el rasgo común] · Listo para imprimir en A4».
2. **HERO** · fondo con degradé de un tono hielo a blanco; arriba, la marca como texto (sin logo). En escritorio dos columnas (texto a la izquierda, visual a la derecha); en celular se apila. Texto, en orden: (a) eyebrow en color de acento con **para quién es** el material; (b) H1 en sans muy pesada (peso 800) con dos frases: qué es + cuántas piezas, y el resultado, con la segunda frase en color de acento; (c) subtítulo de 2-3 líneas que nombra el rango que cubre, el rasgo común de cada pieza y el momento de uso; (d) botón de acento que NO va al checkout: enlace interno a la oferta, con la cantidad dentro del texto; (e) microconfianza en gris, 3 ítems con punto medio; (f) lista de 5 chips (cantidad y formato · acceso inmediato · para siempre · garantía · acceso seguro). Visual: foto 3:2 de una persona del oficio **mostrándole una pieza impresa a su cliente**, esquinas de 20 px y sombra; encima, una píldora oscura translúcida con los tres números de la oferta; y, superpuesto en una esquina, un abanico de hojas del producto · promesa + para quién + el producto en uso, sin precio · H1: «120 fichas ilustradas de [tema], listas para imprimir. Vas a saber cómo explicárselo a cada cliente»; píldora: «120 fichas · 12 colecciones · 6 bonos».
3. **DOLORES: N ESCENAS NUMERADAS** · fondo blanco; en escritorio, foto 3:2 de la escena de trabajo a un lado y el texto al otro. Etiqueta-píldora («¿te pasa esto?») + H2 que anuncia la cantidad («6 escenas en las que dudás») + una línea que **saca la culpa** («no es que te falte conocimiento: delante del cliente no te sale el esquema ni la primera frase»). Después, 6 tarjetas blancas con borde fino en grilla de 2 columnas (1 en celular): número en un círculo claro + la escena **entre comillas, en primera persona, terminada en puntos suspensivos**. Cierre en negrita: «si te pasa una sola, esto lo hicimos para vos». Sin botón · que se reconozca en frases que diría con su boca · tarjeta 1: «No sé si esto lo puedo resolver yo o lo tengo que derivar…».
4. **LA FORMA DE LA SOLUCIÓN** · fondo hielo; etiqueta-píldora + H2 de contraste **«no es X, es Y»** (no es un libro para leer horas, es una guía ilustrada que abrís en segundos) + una línea que reparte roles («decidís vos; la ficha te ordena»). Grilla de 4 tarjetas blancas (2 × 2 o apiladas en celular): ícono lineal en un cuadrado claro redondeado, título corto en infinitivo y una línea. Una de las tarjetas lleva además **3 chips de color** que muestran el código visual del producto (por ejemplo: verde «sí» · ámbar «con cuidado» · azul «consultá»). Sin botón · define el producto por su forma de uso antes de mostrarlo por dentro · tarjetas: «Ordenar lo que ves» · «Sí, con cuidado, consultá» · «Saber hasta dónde podés decir» · «Encontrar al instante».
5. **ANATOMÍA DE UNA FICHA** (bloque propio del formato) · fondo blanco; etiqueta-píldora («mirá por dentro») + H2 («así está armada cada ficha») + una línea («todas tienen la misma estructura: aunque el tema sea nuevo, no te perdés»). Una ficha del producto a buen tamaño (vertical, proporción A4; 420 × 594 en escritorio) sobre tarjeta blanca con sombra, con **5 marcadores numerados** encima (círculos oscuros con borde blanco); al lado (debajo en celular), lista de 5 ítems, uno por marcador: título de 2-4 palabras + una línea de para qué sirve esa parte. Tocar un marcador resalta su ítem. Cierra con un botón que es un enlace interno a la oferta · prueba que el producto está pensado: el cliente entiende una pieza y multiplica por todas · ítems de ejemplo: código y título · ilustración · 4 puntos fijos («qué es · cómo se distingue · causas · cuidados») · recuadro sí / con cuidado / consultá · resumen de 2 líneas.
6. **PARA QUIÉN: 3 MOMENTOS** · fondo hielo; etiqueta-píldora + H2 («te sirve en 3 momentos de tu carrera»); 3 tarjetas blancas en fila (apiladas en celular), cada una con etiqueta-píldora del perfil (quien está aprendiendo · quien ya atiende · quien quiere generar confianza), título con el uso en 3-5 palabras y una línea. Sin botón · segmenta sin excluir: cada perfil ve su uso.
7. **CÓMO SE USA: 3 PASOS** · fondo blanco; foto 3:2 (una persona del oficio con tablet y cuaderno) + etiqueta-píldora + H2 («3 pasos y ya lo estás usando») + lista ordenada de 3 pasos, cada uno con título de 2-3 palabras y una línea: recibís el PDF · buscás la ficha · la usás (celular, tablet o impresa). Sin botón · baja la fricción de «¿y esto cómo me llega?» antes de mostrar el volumen.
8. **LAS COLECCIONES** · fondo hielo; etiqueta-píldora con la cantidad + H2 con la cuenta completa («120 fichas en 12 colecciones de 10») + una línea que invita a tocar. **Carrusel horizontal** de una tarjeta por colección (240 px de ancho): miniatura vertical 2:3 de una ficha de muestra de ESA colección, que al tocarla se abre en grande (lightbox con anterior / siguiente); debajo, nombre de la colección, una línea con 4-5 temas concretos y la etiqueta «10 fichas». Bajo el carrusel, pista «deslizá para ver todo» y botones anterior / siguiente · la abundancia se ve y se toca: una muestra por colección · tarjeta: «[Nombre de la colección] — [tema 1], [tema 2], [tema 3], [tema 4]. 10 fichas».
9. **LOS BONOS, CADA UNO CON SU PRECIO** · fondo blanco; etiqueta-píldora («con 7 bonos») + H2 («además, 7 bonos para usar desde el primer día») + una línea que los une al producto (plantillas y guías para pasar de lo que se aprende en las fichas al trabajo con el cliente). Grilla de tarjetas (4 por fila en escritorio): imagen horizontal 3:2 del bono, etiqueta «Bono N», título, una línea y **su precio individual** en la moneda local (sin tachar). Al pie, una fila «valor total de los N bonos» con la suma, y un botón que es un enlace interno a la oferta · arma el valor del stack con números chicos y creíbles, que después se suman en la oferta.
10. **CONVERSACIONES ENTRE COLEGAS** (en lugar de testimonios) · fondo hielo; etiqueta-píldora («charlas entre colegas») + H2 («con las fichas a mano, pasa esto»); 3 tarjetas de chat en fila (apiladas en celular), cada una con una cabecera clara que dice **el rol, no un nombre** (una colega del trabajo · una compañera de estudio · una profesional independiente) y 4 burbujas alternadas: pregunta en burbuja blanca a la izquierda, respuesta en burbuja de color a la derecha. Cada charla muestra un uso distinto (explicarle a un cliente nuevo · repasar para un examen · contestar una duda puntual). No tiene estrellas, fotos, nombres ni cifras · muestra el producto en uso con la voz del avatar sin afirmar que alguien lo compró · burbujas: «¿Cómo le explicás [tema] a alguien que viene por primera vez?» / «Le muestro la ficha de la colección 1. Con el dibujo se entiende solo.».
11. **OFERTA** (destino de los enlaces internos; primer botón de checkout) · fondo con degradé de blanco a hielo; etiqueta-píldora + H2 («todo el material, hoy a precio de lanzamiento»). Una caja de 720 px con borde y sombra: (a) cinta superior de acento con «precio de lanzamiento · acceso inmediato»; (b) fila de producto: portada 1:1 de 200 px sobre fondo hielo + nombre + una línea de especificaciones (formato · colecciones · rasgo común); (c) «Incluye»: lista de 7 ítems con check; (d) «Lo que recibís y su valor»: tabla de una fila por componente (el producto con su valor + cada bono con el mismo precio del bloque 9); (e) fila «valor total» con la suma **tachada en gris**; (f) caja de precio: «hoy» + el precio final grande + píldora verde con el ahorro en dinero; (g) el mismo contador de la barra, con su frase; (h) BOTÓN de checkout a todo el ancho; (i) microconfianza: una sola vez · acceso inmediato · garantía de N días · un solo punto de cierre, con la suma hecha a la vista: cada número ya se vio antes · botón: «Sí, quiero mis 150 fichas».
12. **GARANTÍA CON CONDICIÓN ESCRITA** · fondo blanco; sello circular con el número de días a la izquierda (arriba en celular) + H2 («N días de garantía. Las condiciones están claras») + un párrafo con **la condición exacta** (qué tiene que pasar para la devolución total) + una línea en letra chica con lo que cubre. Sin botón · saca el riesgo con una regla que se entiende, sin frases de «100 % satisfecho».
13. **FAQ** · fondo hielo, columna de ~820 px; H2 («preguntas frecuentes»); 8 preguntas en acordeón cerrado, tarjetas blancas con borde, respuestas de 1-2 renglones. Reparto: 3 de logística (formato, cuándo llega, se puede imprimir), 1 de alcance que **descalifica un uso** («¿reemplaza la consulta con un profesional?» → no), 1 de perfil («¿sirve si soy estudiante?»), 1 de cobro («¿es una sola vez?»), 1 de garantía («¿y si no me llega?»), 1 de actualizaciones (respuesta que no promete de más). Sin botón · cierra dudas y marca el límite del producto · primera pregunta: «¿En qué formato lo recibo?».
14. **CIERRE** (segundo botón de checkout) · fondo en el tono más oscuro, centrado, columna de 760 px; H2 blanco con el resultado en una frase («para que se lo expliques a cada cliente con seguridad»), una línea con el resumen de la oferta + la garantía, y un botón **claro** (blanco con texto oscuro) al checkout · última pasada emocional, sin precio a la vista.
15. **FOOTER** · el fondo más oscuro, texto gris chico: aviso de alcance (material educativo, no reemplaza el criterio del profesional habilitado, no promete resultados), el mail de contacto de la marca y el copyright · cubre lo legal y deja un contacto que responde.

**Elementos flotantes (fuera del orden):**
- **Barra inferior fija de compra:** fondo blanco con borde superior y sombra; etiqueta chica («precio de lanzamiento») + precio + botón al checkout. Solo en celular (en escritorio va oculta).
- **Lightbox** de las muestras: fondo casi negro al 92 %, botón cerrar y anterior / siguiente.

**Mecánicas:**
- **Cuenta regresiva:** en dos lugares (barra fija y oferta), el mismo reloj. Solo si la oferta termina de verdad (ver las reglas de abajo); sin fecha cierta, no hay reloj.
- **Barras fijas:** dos. La superior (contador + enlace interno) siempre; la inferior (precio + botón) en celular.
- **Carruseles:** uno, el de colecciones (pista con `flex` y scroll horizontal + botones). **Lightbox:** uno, sobre las muestras del carrusel.
- **Marcadores interactivos:** los 5 números sobre la ficha del bloque 5 (botones; el activo se resalta junto con su ítem de la lista).
- **Acordeón:** solo el FAQ, con `<details>/<summary>`.
- **Precio, una sola caja:** aparece en la oferta (bloque 11) y en la barra inferior; no está en el hero, ni en la barra de arriba, ni en el cierre, ni dentro de los botones. El valor de referencia se arma por suma: valor del producto + valor de cada bono = valor total tachado → precio de hoy + ahorro en dinero.
- **Botones:** 7 enlaces de acción. 4 enlaces internos a la oferta (barra fija, hero, fin del bloque 5, fin del bloque 9) + 3 al checkout (oferta, cierre, barra inferior). Ningún botón en dolores, solución, para quién, pasos, colecciones, chats, garantía ni FAQ.
- **Urgencia:** contador (si corresponde) + «precio de lanzamiento» + «hoy, N bonos gratis». Sin cupos ni stock.
- **Ritmo de fondos:** oscuro (barra) → claro (cinta) → hielo a blanco (hero) → blanco → hielo → blanco → hielo → blanco → hielo → blanco → hielo → blanco a hielo (oferta) → blanco → hielo → oscuro (cierre) → el más oscuro (footer). Alterna blanco / hielo en cada bloque; lo oscuro queda solo arriba y abajo.
- **Sistema visual de referencia** (el tuyo sale del Gate 3): una sola familia sans en peso 800 para títulos (H1 44 px, H2 34 px, H3 18 px) y 400 para texto; un tono oscuro `#14304F` (títulos, barra, cierre), un acento `#2563B8` (botones, eyebrows, números), hielo `#F3F7FB` (fondos alternos), claro `#E6EEF8` (píldoras e íconos), borde `#D3DFEE`, texto `#15263A`, gris `#4C5F75`; verde `#13805A` sobre `#E2F3EA` solo para «sí» y ahorro, ámbar `#B2560F` sobre `#FCF0E0` solo para «con cuidado». Botones de 14 px de radio con sombra; tarjetas de 14-16 px con borde de 1 px; píldoras de radio total. Columna de 1120 px (72 px menos para el contenido), 720 px para la caja de oferta, 820 px para el FAQ. Sin serif ni cursivas: es el formato más «de manual» de los siete.
- **En celular:** todo lo que va en dos columnas o en fila se apila; la cinta queda estática.

**Lo que le pide al core offer:**
- Marca en texto, el público en una línea (eyebrow) y la promesa en dos frases: qué es + cuántas piezas / el resultado.
- La unidad del producto con nombre («ficha», «lámina», «plantilla»), la cantidad total, cuántas colecciones y cuántas piezas por colección (la cuenta tiene que cerrar).
- **La estructura interna de la pieza en 5 partes** (nombre de 2-4 palabras + una línea cada una) y el **rasgo común** que está en todas (por ejemplo, un recuadro de 3 colores): es lo que se repite en la cinta, el hero, la solución, la anatomía y la oferta.
- 3 avisos para la cinta y 5 chips de confianza.
- 6 dolores escritos como frases en primera persona, la línea que saca la culpa y la frase de cierre.
- El contraste «no es X, es Y» y 4 rasgos de uso (título + una línea).
- 3 perfiles (etiqueta + uso + una línea) y los 3 pasos de uso.
- Por colección: nombre, 4-5 temas y una pieza de muestra que se pueda leer.
- De 5 a 7 bonos: título, una línea y valor individual; la suma de bonos; el valor del producto; el valor total; el precio final y el ahorro, todo en una moneda.
- 3 mini-diálogos de 4 líneas (un rol y un uso distinto por diálogo), con las palabras del avatar.
- 7 ítems de «incluye».
- Garantía: días, la condición exacta y qué cubre.
- 8 preguntas con el reparto del bloque 13 (una que diga lo que el producto NO es).
- Aviso de alcance del footer y mail de contacto.
- Si hay contador: la fecha y hora ciertas en que termina la oferta.

**Imágenes que pide:** 28 archivos con 15 colecciones y 7 bonos.
- **1 foto de hero** 3:2 (1536 × 1024): una persona del oficio mostrándole una pieza impresa a su cliente, luz natural, ambiente creíble del país.
- **1 abanico de hojas** (1600 × 1080): 5-7 piezas del producto abiertas en abanico, fondo transparente o claro, para superponer al hero.
- **1 foto de escena de trabajo** 3:2 para dolores y **1 foto de uso** 3:2 (persona con tablet y cuaderno) para los pasos.
- **1 ficha completa para la anatomía**, vertical proporción A4, a tamaño que se lea, con lugar para 5 marcadores.
- **1 muestra por colección**, vertical 2:3, legible al abrirla en grande.
- **1 imagen por bono**, horizontal 3:2: la portada o una vista del bono.
- **1 portada del producto** 1:1 para la caja de oferta.
- **0 fotos de personas en los chats, 0 testimonios, 0 logos de medios de cobro.** El sello de garantía es CSS (círculo con el número). Íconos: 4 SVG lineales (tarjetas de solución).

**Reglas de la skill en este formato:**
- **Contador:** según la regla de urgencia de SKILL.md (Fase 5). Si no hay urgencia, la barra fija queda con la frase de la oferta + el botón al bloque de oferta, sin reloj, y la oferta va sin contador.
- **Palabras:** la microconfianza dice «Acceso seguro» y «Una sola vez», la caja de precio dice «Hoy», y los botones (también el de la barra inferior) llevan la fórmula de `metodo/copy-de-landing.md`; nunca «pagar», «pago» ni «comprar».
- **Una sola moneda** y cuenta que cierra: valor del producto + bonos = valor total, y valor total − ahorro = precio, en la moneda del mercado, con el ratio de `metodo/precios-por-mercado.md`.
- **Chats:** son una ilustración de uso, no mensajes de compradores: cabecera con rol, sin nombres, sin fotos, sin hora ni tildes de leído, y con estética propia de la página, no de una app de mensajería.
- **Testimonios:** el formato no trae. Si la regla de la skill (SKILL.md Fase 5) los pide, el carrusel de testimonios va después del bloque 10, sin reemplazarlo.
- **Garantía:** los días y la condición del core offer, con el mismo texto en el hero, la oferta, el bloque 12 y el FAQ.
- **«Acceso inmediato», siempre**, y nunca un plazo en la página; el FAQ de «¿cuándo llega?» se contesta con lo que hace de verdad el checkout.
- **Muestras legibles:** la ficha de la anatomía y las muestras del carrusel son piezas legibles letra por letra, proofreadas una por una (`metodo/imagenes.md`); ninguna con rayas grises ni pseudotexto. Si el producto todavía no existe (mercado nuevo, `metodo/umbral-3-ventas.md`), las muestras se generan como las del vistazo y obligan al producto que después se produzca.
- **Límite del oficio:** si el nicho roza salud, el aviso de alcance del footer y la pregunta que descalifica del FAQ se conservan, y la promesa se verifica en fuente oficial cuando dice «igual que en…» o cita una norma.
- **Cada oferta promete solo lo que entrega:** «para siempre» y «actualizaciones» van solo si el core offer lo sostiene.
- **Publicación:** `metodo/landing-shopify.md` (bloques Custom Liquid con CSS scopeado, o modo HTML) + el checkout externo del usuario; el contacto del footer es el de la marca del usuario.

---

## 4. Requisitos de diseño de los formatos

Valen para cualquiera de los siete. Dentro de un bloque Custom Liquid, «un solo archivo sin nada
externo» se lee como «CSS y JS propios del bloque, sin librerías». Los comentarios de imagen son de
trabajo: se reemplazan todos antes del push.

La regla general: nada de valores por defecto.

- **Tipografía.** Los titulares van en una serif con personalidad y aire de revista cuidada; una
  sans corriente de sistema no sirve para títulos. Se puede sumar, dentro del mismo titular, una
  frase en cursiva de esa serif como golpe de énfasis. El texto corrido sí va en una sans limpia,
  por legibilidad. (Con molde visual o brandbook que diga otra cosa, manda el § 1.)
- **Color.** Una sola tonalidad base, la que le corresponda a la marca, trabajada en no menos de 3-4
  variantes: una oscura para fondos, una clara para acentos y un tono cálido de contraste (dorado,
  crema) para lo que se destaca. La página no puede verse de un único tono parejo: cada sección se
  distingue de la vecina por su variación tonal, no solo por lo que dice.
- **Aparición progresiva.** Cada ítem de dolores, beneficios, qué incluye, bonos y testimonios entra
  «inflándose» cuando llega a la pantalla: parte algo más chico y transparente (`scale(.93)`,
  opacidad 0, unos píxeles más abajo) y termina en su tamaño. Se hace con `IntersectionObserver` en
  JavaScript puro, con una demora pequeña y escalonada entre los ítems de una misma lista, para que
  entren en fila y no en bloque. Pasa una única vez por elemento, no en cada scroll. Con
  `prefers-reduced-motion` activo se desactiva entera. El estado oculto lo aplica el mismo script:
  si el script no corre, se ve todo.
- **Mobile primero, sin excepciones.** La mayor parte de las visitas llega desde el celular: la
  página se diseña para esa pantalla y después se adapta al escritorio, nunca en el otro sentido.
  Dolores, beneficios y qué incluye tienen que leerse cómodos en el teléfono: una columna, texto
  con aire contra los bordes, íconos que no le roben ancho al texto y cero scroll horizontal en
  toda la página. Lo que en escritorio va a dos columnas o lado a lado, en el celular se apila.
- **Contador regresivo.** Sigue la regla de urgencia de SKILL.md (Fase 5): o una fecha de cierre
  real, igual para todos, o el contador por sesión que vence los bonos. Sin urgencia, no hay contador.
- **Botones de compra.** Todos van al link de checkout del usuario (con el marcador de checkout que
  usa `metodo/landing-shopify.md`). Si todavía no hay link, quedan con `href="#"` y al terminar
  avisás en una línea cuántos son y dónde están.
- **Un solo archivo.** HTML con su CSS adentro, autosuficiente, pensado primero para celular, sin nada externo.
- **Comentarios de imagen.** En cada lugar donde va una imagen que se genera aparte, dejá un
  comentario `<!-- IMAGEN: [qué imagen va acá] -->` que incluya el estilo esperado (por ejemplo,
  «mockup de tapa dura con la paleta de la marca»), para que lo generado después combine con el resto.
- **Idioma.** Todo el copy en el idioma del país destino y con su forma de hablar (en Argentina, de
  vos), directo y cálido, sin tono de texto generado.
- **Palabras vedadas.** En nada visible aparecen «pagar» ni «pago», y ningún botón dice «compra»
  (funcionan «Sí, quiero mi kit», «Sí, quiero empezar hoy»). Los medios de cobro llevan el nombre de
  cada marca; si hace falta encabezarlos, alcanza con «Aceptamos».

---

## 5. Mockups de la página

Se generan con el generador de imágenes de la skill (`metodo/imagenes.md`) y los prompts base del
brandbook § 6; estos criterios dicen QUÉ tiene que tener cada tipo de mockup en estos formatos.
Orden: primero el mockup principal; aprobado ese, el del combo (formatos 3 y 4) y los bonos de a
uno. Cada imagen se revisa letra por letra antes de usarla.

**Para todas las imágenes:**

- Antes de generar la primera, analizá qué funciona visualmente en ese nicho (colores,
  composiciones y objetos que aparecen en los productos parecidos que venden bien) y sostené esa
  conclusión en todas las imágenes que sigan.
- Su trabajo es vender, no adornar. Cada una tiene que verse profesional, creíble y de primera
  línea, al nivel de una marca grande; nunca genérica ni con aspecto de imagen generada.
- Calidad antes que velocidad: es preferible tardar y que salga excelente a resolverla rápido y
  que quede mediocre.
- Todas las de un mismo producto forman una familia: misma paleta, mismo estilo fotográfico, mismo
  nivel de terminación, para que juntas en la página se lean como una sola marca.

**Mockup principal:**

- Una escena cotidiana y despojada; nunca fondo blanco ni estudio neutro. El ambiente y los objetos
  (lo que hay sobre la mesa, la decoración) salen del nicho del producto, no de una oficina cualquiera.
- Elementos obligatorios: el libro de tapa dura del producto (portada con el nombre y una bajada
  breve, en la paleta de la marca), una notebook con el producto digital abierto (el sitio o el
  contenido) y por lo menos un dispositivo más (tablet o celular) con otra vista del contenido
  (un catálogo, una guía rápida).
- Siempre hay una persona interactuando con esos elementos (los mira, sostiene el libro, da vuelta
  una página), con el rostro a la vista (ni de espaldas ni cortado) y una expresión contenta,
  natural, de satisfacción con el producto, sin pose para la cámara. Es el único de los tres tipos
  con gente: ni el del combo ni los de bonos llevan personas. (Excepción: el mockup principal del
  formato 6, que va sin persona; ver su ficha.)
- Luz cálida y natural, con estética de fotografía editorial; nunca un render 3D genérico ni clip-art.

**Mockup del combo (solo formatos 3 y 4):**

- Todos los libros de tapa dura del combo de pie, uno junto al otro (3 o 4 según el formato), cada
  uno con su portada y su título.
- Arriba, bien visible, la cifra grande del combo («3X1» o «4X1»).
- Indicado con claridad cuáles van de regalo («+2 DE REGALO» o «+3 DE REGALO»).
- La leyenda «OFERTA POR TIEMPO LIMITADO» solo si la oferta tiene un final cierto.
- Fondo y tipografía del texto promocional acordes al nicho y a la paleta (ajustados al tono del producto).

**Mockup de bono individual:**

- Un libro de tapa dura del bono en cuestión (número y título), con una portada ligada al contenido
  de ESE bono; ni una portada genérica ni la del producto principal.
- Fondo y objetos ligados al nicho **y** al bono puntual (un bono de desayunos rápidos lleva esos
  ingredientes de fondo).
- Cada bono de una misma oferta tiene un fondo diferente: no se repite ninguno, aunque todos
  compartan el tema general del producto.
- Foto sencilla, sin recargar, con el foco en el libro. Sin personas.
- La misma identidad visual (paleta, estilo fotográfico, terminación) que el mockup principal ya
  aprobado, para que se vea de la misma familia: de un bono a otro solo cambian el título y
  contenido del libro y el fondo.
