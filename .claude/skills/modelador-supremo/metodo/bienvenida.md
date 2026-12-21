# Producir el «Bienvenida y Notas de Compra»

**La pieza que habilita el lanzamiento.** Es el PDF que el checkout entrega desde la primera
venta, y el que hace posible el umbral de 3 ventas: promete los materiales «por email en un plazo
máximo de 48 h», y esas horas son la ventana en la que se producen. Sin él el comprador pagaría y
no recibiría nada.

> ⚠️ **Ninguna campaña se prende sin este archivo cargado en el checkout.**

## 1. Qué es y qué no es

| Es | No es |
|---|---|
| Un acuse de recibo con cara de producto | Un entregable |
| El inventario de lo que va a llegar | El acceso a lo que va a llegar |
| 3 páginas | 5 páginas con links |
| Provisorio por diseño | Definitivo |

Cuando los entregables existen, lo reemplaza el **documento maestro** (el mapa de acceso con
botón + dirección escrita por pieza). Ese día el provisorio sale del checkout: su texto pasa a ser
mentira en el momento en que los archivos existen.

## 2. De dónde sale el contenido

Nada se inventa. Todo está escrito aguas arriba:

| Bloque del PDF | Fuente |
|---|---|
| Nombre, subtítulo, pilares del pie de portada | §1 y §4 del core offer |
| Párrafo de bienvenida | §3 promesa + §4 big idea |
| Lista de entregables (título + 2 líneas) | §7 |
| Lista de bonos | §8 |
| Paleta, tipografía, motivo gráfico | `BRANDING.txt` §1-3 |
| Email e Instagram | la config de la skill |

## 3. Las 3 páginas

**Página 1 — Portada.** Encabezado con marca y ruta · ojo `BIENVENIDA Y NOTAS DE COMPRA` · título
del producto con un `<em>` de segunda línea · bajada de dos renglones · regla · línea de pilares
separados por `·` · pie.

**Página 2 — Bienvenida + entregables.** Ojo `BIENVENIDA` · título de agradecimiento en segunda
persona · párrafo que le devuelve **la decisión que tomó** (no «gracias por tu compra»: *«decidiste
dejar de empezar de cero cada lunes»*) · párrafo de confirmación · **la caja `aviso`** · lista
numerada de los entregables con ficha `1..N`.

**Página 3 — Bonos + contacto.** Ojo `TUS REGALOS` · lista con ficha `B1..Bn` · separador ·
contacto (email + Instagram) · **cierre de dos frases**: una que le da algo para hacer ya, y otra
que proyecta el resultado.

### La caja `aviso` — el corazón de la pieza, y donde todos se equivocan

Pasó por cinco correcciones nativas seguidas, en cinco idiomas, hasta llegar a esta fórmula. Cada
versión anterior quitaba una justificación y dejaba otra; la lectura de un comprador recién pagado
fue siempre la misma: *«me están contando que hay un paso humano, que puede no estar completo, y
que lo arman cuando pago»*.

**La regla que cierra todo: un plazo se ANUNCIA, no se explica.** Tres párrafos, ninguna
justificación:

1. **La posesión, no el proceso.** *«Recibimos tu pago: la colección es tuya.»*
   (No «está reservada», que se lee «guardada en algún lado hasta…».)
2. **El plazo, en su párrafo `fuerte`, como MÁXIMO GARANTIZADO.** Un techo tranquiliza; un rango
   («24 a 48») hace calcular. *«Los archivos van al email que usaste en la compra, en un plazo
   máximo de 48 horas.»*
3. **La concreción + la red de seguridad, juntas y cortas.** *«Llegan desde <email de la marca>:
   guardá la dirección en tus contactos y mirá la carpeta de spam. Si no llega, escribinos.»*

**Lo que se cayó, y por qué no vuelve:**

| Frase que parecía tranquilizar | Lo que lee el comprador |
|---|---|
| «Estamos actualizando parte de los materiales» | el producto no estaba listo cuando pagué |
| «No es descarga inmediata. Es a propósito.» | defensivo; llama la atención sobre lo que falta |
| «Verificamos cada envío uno por uno» | proceso artesanal, lento, producto sin terminar |
| «…completa y lista para usar» | ¿entonces podía estar incompleta? |
| «Si pasadas las 48 h no llegó nada, te lo reenviamos el mismo día» | repite el plazo, describe el fracaso, y «si podés el mismo día, ¿por qué tarda dos?» |

**Si el producto es una APP o un acceso** (no archivos), el motivo que tranquiliza es otro: *«te
lo mandamos a vos, a la dirección de tu compra, no por un link público que cualquiera puede
hacer circular»*. Y se nombra la contradicción antes de que la piense: *«la herramienta genera tu
plan en dos minutos; lo que te llega por email es tu acceso»*.

### Coherencia puertas adentro del PDF

- **Contar los recordatorios de que todavía no tiene nada. Tiene que haber UNO: la caja.**
  Un corrector encontró seis en tres páginas — «reservada», «antes del envío», «plazo máximo»,
  «spam», «LO QUE VAS A RECIBIR», «mientras esperás» — y dos implícitos en las frases de cierre
  («en la próxima sesión» pone al comprador a hacer la cuenta). Se cambian por frases ancladas en
  el evento, no en el calendario.
- **Ninguna promesa de inmediatez antes de la caja.** «A partir de ahora tus veinte minutos se
  preparan en treinta segundos» tres líneas antes de pedir 48 h es un latigazo.
- **El pie de portada no habla de la entrega**, ni para negar la inmediatez: va contenido
  («pago único · 64 fichas · 3 regalos»). La entrega se nombra una sola vez, en la caja.
- «¿Una duda, un problema?» le planta la palabra *problema* a alguien que no recibió nada. Va
  «¿Alguna duda? Escribinos».
- **La landing NO se toca por el plazo.** Sus «acceso inmediato» se quedan: viven en la parte más
  caliente de la ruta de conversión, y la incoherencia solo la ve alguien que ya pagó. Se acepta a
  sabiendas.

## 4. Cómo se construye

```
<producto>/Bienvenida/build/
├── index.html        las 3 <section class="hoja">  (molde: plantillas/bienvenida/index.html)
├── estilo.css        derivado del BRANDING           (molde: plantillas/bienvenida/estilo.css)
├── bienvenida.json   nombre del PDF, frases exigidas, textos de pie, diacríticas del idioma origen
└── esporta.py        Chrome headless → PDF + los chequeos
```
- **El molde está en español y se traduce ENTERO al idioma del mercado**: los ojos («BIENVENIDA
  Y NOTAS DE COMPRA», «TUS REGALOS»), los títulos, la caja, el pie, el cierre. Y con él
  `bienvenida.json`: `frases_exigidas` en el idioma destino (con «48» en la forma local: «48 ore»,
  «48 heures»), `pies` con los textos nuevos, y `diacriticas_ajenas` = `"ñ¿¡"` cuando el destino
  no es español, para cazar lo que quedó sin traducir.
- **A4** (`@page { size: A4; margin: 0 }`, `.hoja { width:210mm; height:297mm }`).
- Sin imágenes: se sostiene con tipografía, color y reglas. Pesa ~65 KB.
- **Fuentes del sistema**, no de Google Fonts: en Chrome headless una fuente remota que no llega
  deja el PDF con la fallback sin avisar.
- `estilo.css` toma los colores del brandbook: fondo base, texto, acento de marca para fichas y
  barra del pie, y **el acento de valor una sola vez por página** (el plazo).
- **El PDF terminado va a la carpeta madre del producto**, no a `build/`: `esporta.py` lo escribe
  ahí solo, así existe una sola copia y no hay forma de cargar una vieja en el checkout.

## 5. Los chequeos de `esporta.py` (existen porque todos fallaron alguna vez)

**a) Frases exigidas.** El nombre del producto, el ojo de portada, el «48», **cada entregable y
cada bono por su título**, el email y el Instagram. Los títulos llevan `letter-spacing` y el
extractor los saca letra por letra (`B I E N V E N I D A`): la comparación se hace **sin
espacios**.

**b) Texto tapado por la barra del pie.** La barra mide 17 mm y se dibuja **encima** del
contenido: un bloque que caiga ahí no se recorta, se esconde, y el chequeo de frases lo da por
bueno igual. Se mide la posición de cada bloque contra `alto − 17 mm`. Si se cambia el texto de
un pie, se actualiza la lista de exclusión en `bienvenida.json`.

**c) Rastros de otro idioma.** Grep de las diacríticas exclusivas del idioma en que se pensó
(`ñ¿¡` si se escribió en español; `ěščřžůťďň` si se portó del checo).

Y siempre: 2-4 páginas, A4, y un `_pN.png` por página **para mirarlas**. Un PDF que pasa los
chequeos y se ve mal, se ve mal igual.

## 6. El pase de corrección nativa — obligatorio

El texto se extrae del **PDF renderizado** (no del HTML) y se le pasa a un corrector nativo
(Codex si lo tenés; si no, un subagente `Agent` que no vio la sesión), con esta consigna y no la
de una landing:

> *«Sos alguien que acaba de pagar y tiene que ESPERAR hasta 48 h. ¿El texto te da confianza, o
> te da la impresión de que el producto no está listo? Señalá cualquier frase que pueda
> inquietar, decepcionar o dar ganas de pedir reembolso. Contá cuántas veces te recuerdan que
> todavía no tenés nada.»*

Esa pregunta es la que encontró todos los problemas de la caja. Un proofread de gramática no los
habría visto: el texto era correcto, el **encuadre** era el que fallaba.

## 7. Checklist de cierre

- [ ] Entregables y bonos coinciden **uno a uno** con §7 y §8 del core offer
- [ ] Caja `aviso` con la fórmula de §3: posesión · plazo máximo en su párrafo `fuerte` ·
      concreción + red de seguridad de cuatro palabras. **Ni una frase que justifique la demora.**
- [ ] Un solo recordatorio de la espera en todo el documento; ninguna promesa de inmediatez antes
- [ ] Pie de portada con contenido, no con entrega
- [ ] `estilo.css` con la paleta del brandbook
- [ ] `esporta.py` en verde: frases, nada tapado, sin rastros
- [ ] Pase nativo hecho con la pregunta del tono
- [ ] Las 3 imágenes `_pN.png` miradas
- [ ] PDF en la carpeta madre del producto
- [ ] **Cargado en el checkout** (lo hace el usuario) — recién ahí se prenden los ads
