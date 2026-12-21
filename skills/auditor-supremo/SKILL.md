---
name: auditor-supremo
description: Audita una lista de infoproductos espiados en Facebook Ads Library, verifica anunciante por anunciante contra el umbral de validación (15 anuncios con 8+ días sobre la misma oferta), entra al embudo a confirmar qué vende y devuelve el top 6 que sí vale modelar. Usar cuando el usuario dice "auditá mi lista", "revisá estos infoproductos", "cuáles de estos me conviene modelar", "top 6 para modelar", o pega/comparte una planilla de competidores.
---

# Auditor supremo

El usuario trae una lista de 10-40 infoproductos que espió en Facebook Ads Library (nombre,
link de biblioteca, link de landing, a veces cuántos anuncios tiene). La skill los verifica uno
por uno y devuelve **el top 6 que vale modelar, con la razón de cada uno**.

## El umbral de validación

> **Un infoproducto está validado cuando tiene 15 o más anuncios activos que llevan 8 días o más
> corriendo, todos sobre la misma oferta.**

Las tres partes valen lo mismo:

- **15 anuncios** — menos que eso es un test, no una campaña.
- **8 días corriendo** — nadie deja pagando ocho días lo que no vende. Los de esta semana no
  prueban nada.
- **La misma oferta** — la parte que se saltea siempre. Una página puede tener 60 anuncios que son
  cuatro productos distintos: ninguno llega a 15. **Esto se confirma entrando al embudo, no
  mirando el creativo** (Paso 4).

Lo que no llega al umbral **no entra al top 6**. Si solo cinco lo pasan, se entregan cinco y se
dice por qué. **Nunca rellenar el podio.**

## Los dos entregables

1. **El ranking** — top 6, con el número que lo sostiene y por qué se modela.
2. **La corrección de método** — qué está mal en cómo se armó la lista.

⚠️ **El segundo suele valer más que el primero.** El ranking sirve una vez; el método corregido
sirve en todas las listas siguientes. Nunca entregar solo el top 6.

## Requisito excluyente ⛔

**El conector oficial de Meta Ads (`ads_library_search`) es obligatorio. Sin él la skill no corre.**
No hay modo degradado: de ahí salen la cohorte, la antigüedad y el arsenal. Sin esos números no hay
auditoría, hay opinión.

### Paso −1 — Comprobar el conector antes de tocar la lista

Antes de leer la lista, **verificar que `ads_library_search` esté disponible** (si figura como
diferida, cargarla con `ToolSearch`; que esté diferida es normal y no es un problema).

- **Está** → seguir con el Paso 0.
- **No está** → **detenerse ahí**. No auditar, no estimar, no adelantar un ranking «provisorio»
  con lo que dice la planilla: sería exactamente el error que la skill existe para evitar.
  Explicar en dos líneas por qué hace falta y entregar la guía de instalación de
  **`referencias/instalar-conector-meta.md`** (dirección del servidor, los dos caminos de
  instalación y cómo comprobar que quedó). Ofrecer retomar la auditoría cuando esté conectado.

También hace falta un **navegador** (Browser o Chrome MCP) para entrar al embudo. Sin navegador se
puede medir el arsenal, pero **no se puede validar nada**: los candidatos quedan como *sin
verificar*, nunca aprobados.

El conector es de **solo lectura** sobre la biblioteca pública: no toca cuentas publicitarias, no
gasta presupuesto, no modifica nada.

**La skill tiene permiso explícito de entrar al embudo de cada candidato** — abrir el anuncio,
seguir el link de destino, recorrer la landing hasta el checkout. Es la única forma de saber si los
60 anuncios de una página son una oferta o cuatro.

---

## Paso 0 — Normalizar la lista (sin abrir la biblioteca todavía)

Armar una tabla interna con una fila por producto: **#, nombre, page_id, link de biblioteca,
landing, país, y los números que anotó el usuario**.

Acá se caen filas sin gastar una sola consulta:

- **Deduplicar por `page_id` y por dominio.** Dos filas con distinto nombre y el mismo `page_id`
  son un producto, no dos. Pasa siempre.
- **Detectar links que no sirven para medir**: un link de anuncio suelto (`?id=…`) no permite
  contar nada, y un link de *búsqueda por keyword* devuelve un total del buscador, no del
  anunciante. Ver `referencias/trampas-de-la-lista.md`.
- **Anotar los filtros que traiga el link** (`country=`, `start_date[max]=`). Si el usuario filtró
  por país y vos medís global, los números no van a coincidir — **y no es error suyo**.

Cerrar el paso con el conteo real: *N filas → M anunciantes distintos*.

## Paso 1 — Filtro de nicho saturado

Se aplica **antes** de la biblioteca, para no pagar el costo de analizar lo que iba a caer igual.

Caen por defecto: **bajar de peso, recetarios genéricos, salud de consumo, "ganá dinero online"
sin mecanismo**. Preguntar una sola vez si hay otros nichos que el usuario quiera excluir (los
que ya testeó, los que no le interesan) y sumarlos.

Listar qué cayó y por qué. No pedir confirmación: seguir.

## Paso 2 — Filtro de estructura

De lo que sobrevive: **¿es un infoproducto modelable?** Un catálogo, una institución acreditada,
una marca personal y un servicio presencial **no se modelan**, por mucho que anuncien.

Leer **`referencias/descartes.md`** — los patrones de descarte con cómo se detecta cada uno. Cada
descarte se escribe con su motivo en una línea. Un descarte sin motivo escrito no es un descarte,
es una opinión.

⚠️ **Una app NO se descarta.** Si tiene anuncios activos con permanencia, el dolor está validado y
hay gente pagando por resolverlo — que el competidor lo entregue como software no obliga a
entregarlo igual. Se mide como cualquier otra página y en la ficha se anota **con qué formato se
modelaría** (ebook, pack imprimible, guía). Lo que valida un anuncio es **el dolor, no el formato**.

### 🔒 Gate 1

Mostrar **lo que cae (con motivo) y la lista de lo que se va a medir**. Confirmar antes de seguir
— medir treinta páginas y entrar a treinta embudos cuesta, y a veces el usuario ya sabe que la
mitad no le interesa.

---

## Paso 3 — Medir ⚠️ (el paso donde se falla)

**Leer `referencias/medir-en-ads-library.md` ANTES de la primera consulta.** No es opcional. El
error de este paso no se nota: devuelve números plausibles y falsos.

Las tres reglas, en corto:

1. **`limit: 50` siempre** (el máximo). La tool devuelve los anuncios **del más nuevo al más
   viejo** y corta en `limit` → con un limit chico, el más viejo que ves es **un piso**, no la
   antigüedad de la página.
2. **Comparar contra `estimated_total_count`.** Si el total no supera lo devuelto, la cohorte y la
   antigüedad son **exactas**. **Si lo supera, no se reporta un piso: se pasa al filtro de fechas
   de la biblioteca web** (`start_date[max]`, §5 de la referencia), que devuelve la cohorte exacta
   en una sola carga y no pide login. Un `≥` es el último recurso, no el resultado normal. La tabla
   final lleva una columna que dice si cada número es exacto o piso.
3. **`page_ids` + `countries` juntos.** Sin país, el arsenal es global — y el link de biblioteca
   que vas a entregar sí va filtrado por país, así que el número y el link describirían cosas
   distintas.

Con `ad_creation_time` de cada anuncio, partir los activos en dos:

- **Churn** — creados hace menos de 8 días. **No prueban nada**: es la tanda de esta semana.
- **Cohorte 8+** — creados hace 8 días o más y **todavía activos**. Estos sobrevivieron.

**Se reporta siempre el par `cohorte 8+ / total activos`, nunca el total solo.** Y si la cohorte es
chica, se dice aunque el total impresione: una página con 380 activos y 0 en la cohorte no es un
gigante, es un script quemando creativos.

⛔ **Nunca** afirmar «cohorte 8+ = 0», «es un tester» o «los creó todos hoy» desde una muestra
truncada. Es la afirmación más cara del informe y la más fácil de equivocar.

## Paso 4 — Entrar al embudo y confirmar la oferta

Solo para los que quedaron cerca o arriba del umbral. **Método completo en
`referencias/verificar-el-embudo.md`** — se lee antes de abrir el primer link.

Tres preguntas, en este orden. Cualquiera que falle elimina al candidato **por más volumen que
tenga**:

**A · ¿Es una marca personal consolidada?** → descartar. Su producto barato de entrada es carnada
de una escalera cara (mentoría, comunidad, high-ticket) que el que modela no tiene. Se modelan
**productos, no marcas**. Lo que se busca son **páginas fantasma**: nombre genérico o de producto,
sin gurú detrás, que viven o mueren por la economía del front-end.

**B · ¿A qué lleva el clic?** → abrir el `ad_snapshot_url`, seguir el link de destino, recorrer la
landing. Clasificar el embudo (VSL / TSL / quiz / checkout directo) y anotar **qué dolor resuelve,
a quién y a qué precio**. ⚠️ **No descartar por «no veo el botón»**: en las VSL el CTA aparece a los
10-15 minutos a propósito. La pregunta es *«¿esta página está armada para venderme algo?»*. Y si el
destino es una **app o un producto físico**, se anota el dolor y el **formato equivalente** con el
que se modelaría, no las funciones del software ni el envío.

**C · ¿Los anuncios son de la misma oferta?** → la verificación que define el umbral. Comparar los
links de destino de los anuncios de la cohorte:

- Todos a la misma landing → **una oferta**. La cohorte cuenta entera.
- A landings distintas → **la página corre varias ofertas**. Hay que **recontar por oferta**, y
  cada una compite sola contra los 15. Es el caso donde una página de 60 anuncios no valida nada.
- La misma oferta en varias fanpages → **suma, no resta**: es el patrón de esconderse de los
  cloners, y es señal fuerte.

## Paso 5 — Aplicar el umbral

Con la cohorte ya limpia por oferta:

| | |
|---|---|
| **VALIDADO** | ≥15 anuncios en cohorte 8+ sobre la misma oferta, embudo verificado, página fantasma |
| **NO VALIDADO** | pasa la estructura pero no llega al umbral. Se lista con su número, no entra al top |
| **DESCARTADO** | falla estructura, marca personal o embudo. Con motivo escrito |
| **SIN VERIFICAR** | no se pudo medir o no se pudo abrir el embudo. Se dice qué falta |

## Paso 6 — Rankear los validados

Puntuar de 0 a 3 en cada eje. **Un 0 en cualquiera es descarte, no puesto bajo.**

| | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| **Evidencia** — ¿cuánto vende? | cohorte 8+ de 50 o más, o anuncios de 45-90+ días con **escalonamiento** (cohortes sucesivas a 10·20·40·60 d) | cohorte de ~30, o antigüedad de 30-45 días | cumple el umbral y nada más (15-29) | no llega a 15 en cohorte 8+ |
| **Modelabilidad** — ¿lo puedo hacer? | un producto, un avatar, entregable digital reproducible — **incluye la app cuyo dolor se resuelve en papel** | producto claro pero con algo que reemplazar (comunidad, soporte, formato) | el valor está en el software mismo (algo que calcula, edita o corre) o necesita un activo que no tenés | catálogo, institución, marca personal, servicio |
| **Economía** — ¿deja plata? | precio visible + checkout directo + stack de bonos + order bumps | precio digno y embudo simple | piso de precio del mercado de origen (R$9,90 / S/10 / US$4,90) | embudo por comentario o DM, gratis + webinar, suscripción |

**Desempate, en este orden:** escalonamiento de cohortes → antigüedad → **hueco de arbitraje**
(la misma oferta corriendo fuerte en un mercado y ausente en otro vale más que una que ya está en
todos). Nunca desempatar por volumen total de anuncios.

**Dos datos que se anotan aparte para cada finalista:**

- **Los creativos duplicados.** El mismo creativo repetido 10-20 veces dentro de la cohorte ya ganó
  el test interno del anunciante: esos `ad_snapshot_url` son **los ángulos a modelar primero**.
- **El veredicto de nicho.** Si varios de la lista atacan la misma promesa: **ENTRAR** (2-6
  jugadores, ninguno domina) · **SUBNICHO** (7+ con creativos calcados: validado pero saturado,
  proponer 3 subnichos) · **WHALE DOMINANTE** (uno domina: no competirle de frente, modelarlo y
  lanzarlo en un mercado con hueco).

### 🔒 Gate 2

Mostrar la tabla medida completa y el top 6 propuesto **antes** de escribir el informe. Es donde
el usuario dice «este no me interesa» y se ahorra reescribir la pieza entera.

## Paso 7 — El informe

**El entregable es un archivo `.html` guardado en disco. Siempre, y solo eso.** Nada de publicarlo
como artifact ni de subirlo a ningún lado: se escribe el archivo, se guarda junto a la lista que se
auditó y se le pasa la ruta al usuario. Un HTML autocontenido se abre en cualquier navegador y se
manda por mail o WhatsApp sin depender de ninguna cuenta.

⚠️ **El informe se abre en Google Chrome, y lo dice él mismo.** Arriba lleva el apartado **«Cómo
abrir este informe»**, porque dentro de un visor de vista previa —el de Claude, el del gestor de
archivos— **los botones de Ads Library no funcionan**: esos visores recortan el enlace en el signo
de pregunta, y ahí viaja el anunciante. Facebook no da error, muestra su pantalla de inicio.

Además, **cada acceso va dos veces: como botón y como dirección escrita** —debajo de cada grupo de
botones y en la sección «Direcciones completas» del final—. Detalle y checklist en
`referencias/informe.md` §3.

> Si en un informe fallan **todos** los links de biblioteca y funcionan **todos** los de landing:
> las URLs están bien. Es el visor.

Estructura, links y sistema de diseño en **`referencias/informe.md`**. Esqueleto listo para llenar
en **`plantilla/informe.html`** — se copia, se reemplaza el contenido y se guarda con nombre propio.

---

## Reglas duras

- **Cada descarte lleva motivo escrito.** Sin excepción.
- **Cada número lleva su marca de exacto o piso**, y se reporta como par `cohorte / total`.
- **Nada entra al top sin embudo verificado.** Es preferible un top de cuatro reales que uno de
  seis con dos inventados.
- **Antes de decir que un dato del usuario está mal, reproducir su consulta con sus filtros.**
  Un número que no coincide suele ser una pregunta distinta, no un error.
- **No inventar antigüedades ni conteos.** Si no se pudo medir una fila, va en «lo que falta» con
  qué haría falta para cerrarla (casi siempre: el link de la página, no el del anuncio).
- **Los productos auditados son del usuario.** Se analizan y se entregan; no se archivan en ningún
  vault ni memoria. Lo único que se guarda es el método.
- **El informe se escribe en neutro**, sin mencionar el negocio de quien audita.

## Archivos de la skill

| Archivo | Cuándo se lee |
|---|---|
| `referencias/instalar-conector-meta.md` | Paso −1, si falta el conector: se entrega y se para |
| `referencias/medir-en-ads-library.md` | **Obligatorio** antes del Paso 3 |
| `referencias/verificar-el-embudo.md` | **Obligatorio** antes del Paso 4 |
| `referencias/descartes.md` | Paso 2 y Paso 6 |
| `referencias/trampas-de-la-lista.md` | Paso 0 y al redactar el diagnóstico |
| `referencias/informe.md` | Paso 7 |
| `plantilla/informe.html` | Paso 7 |
