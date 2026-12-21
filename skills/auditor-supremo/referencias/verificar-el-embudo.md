# Entrar al embudo

Volumen y longevidad **no alcanzan**. Un anunciante puede tener 1.000 anuncios corriendo tres meses
y no ser modelable. Y una página con 60 anuncios puede estar corriendo cuatro ofertas distintas:
ninguna llega al umbral, pero el conteo de la página dice que sí.

Las tres preguntas de este archivo son **eliminatorias**: no puntúan, dejan afuera. Se corren
sobre cada candidato antes de que entre a cualquier ranking.

---

## A · ¿Es una marca personal consolidada? → descartar

Un coach o gurú con nombre propio, cara, autoridad y audiencia ya construida **rompe la lógica de
la auditoría**. Su infoproducto de entrada de US$ 12-19 es un **tripwire**: no lo corre porque ese
front-end sea rentable solo, sino para capturar comprador y subirlo por su escalera de valor
—mentoría, comunidad, high-ticket—, que es donde está el rédito.

- Su volumen y su longevidad validan **la marca y el back-end**, no que el producto de entrada se
  sostenga solo.
- El que modela **no tiene esa marca ni esa escalera**: copiar el front-end lo deja sin el motor
  económico que lo sostiene.

**Señales de marca personal:** nombre de persona como página · la misma cara o voz en todos los
creativos · autoridad explícita («como te enseñé», seguidores, prensa) · webinar o evento en vivo ·
«mi método» · mentoría o coaching visible en el funnel.

**Lo que sí se busca — la página fantasma:** nombre genérico o de producto, sin gurú detrás, que
vive o muere por la economía del front-end. Ahí el volumen sostenido **sí** prueba que el producto
de entrada es rentable por sí solo.

> **Regla de oro: se modelan productos, no marcas.** Un candidato válido es una oferta que un
> desconocido sin audiencia podría relanzar y que se banca sola.

## B · ¿A qué lleva el clic?

**Nunca asumir el embudo por el anuncio.** Uno o dos minutos por candidato:

1. Abrir el **`ad_snapshot_url`** del creativo. Ahí se ve el creativo y el **link de destino**.
2. **Seguir ese link** hasta la landing real y avanzar un paso más: scrollear, buscar el botón de
   compra, llegar al checkout.
3. Leer la página (`get_page_text` / `read_page`) y **clasificar el embudo**: VSL (video largo +
   botón) · TSL o advertorial que empuja a una oferta · quiz o encuesta → oferta · checkout directo
   o página de producto con precio.
4. Anotar **qué infoproducto vende y a qué precio**.

**Pasa** si el clic termina en una página **diseñada para vender un infoproducto**, aunque el botón
esté diferido.

> ⚠️ **No descartar por «no veo el botón».** En las VSL el CTA aparece recién al minuto 10-15, a
> propósito. La pregunta correcta no es *«¿hay botón ahora?»* sino **«¿esta página está armada para
> venderme algo?»**: ¿hay promesa arriba, video corriendo, producto prometido? Si sí, pasa —
> anotarlo como «VSL con botón diferido».

**Falso positivo típico:** el clic lleva a **puro texto que no empuja a ninguna oferta** — sin
video con promesa, sin producto prometido, sin CTA ni siquiera diferido. Contenido que se agota en
sí mismo. Igual de sospechoso: link roto, redirect a una home genérica, o una página que solo junta
seguidores o leads sin prometer nada. **Si no está armada para vender, no hay oferta que modelar**,
por meses que lleve corriendo.

Si no se pudo verificar (link caído, login, geobloqueo), **decirlo explícito**: queda como
*sin verificar*, nunca como aprobado.

## C · ¿Los anuncios son de la misma oferta?

La verificación que define el umbral, y la que casi nadie hace. Comparar el **link de destino** de
los anuncios de la cohorte 8+ (los duplicados se agrupan: el mismo creativo repetido cuenta como
uno a este efecto):

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| Todos a la **misma landing** | una oferta | la cohorte cuenta entera contra los 15 |
| A **landings distintas** | la página corre varias ofertas, o todavía está testeando | **recontar por oferta**: cada una compite sola contra los 15 |
| La **misma oferta en varias fanpages** | se esconde de los cloners | **suma**: es señal fuerte, y se entrega un link de biblioteca por fanpage |

⚠️ El caso que hay que cazar: **una página con 60 anuncios activos y cuatro ofertas** parece un
gigante y no valida ninguna. Al revés también pasa: dos fanpages con 9 anuncios cada una sobre la
misma oferta **sí** validan.

Si no alcanza con el link de destino (mismo dominio, productos distintos), mirar el precio y el
nombre del producto en el checkout. Es lo que desempata.

## D · ¿El front-end se sostiene solo?

Aunque venda algo y no sea marca personal, preguntarse **de dónde sale la plata**. Si el producto
barato es claramente la puerta a upsells agresivos de mentoría o coaching, el front-end **no está
validado como producto rentable por sí solo**.

Modelable = el infoproducto de entrada se banca solo.

---

## Qué se anota de cada candidato verificado

- **Tipo de embudo** verificado: VSL / TSL / quiz / directo.
- **Qué vende y a qué precio**, con la moneda.
- **Tipo de página**: fantasma (✅) o marca personal (⛔).
- **La oferta a la que apunta la cohorte** y si la página corre más de una.
- **Los `ad_snapshot_url` de los creativos más duplicados** — son los ángulos a modelar primero.
- **Dos o tres hooks citados literal**, en el idioma original.
