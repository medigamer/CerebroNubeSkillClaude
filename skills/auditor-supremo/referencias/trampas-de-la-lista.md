# Las trampas de la lista misma

La mitad del valor del informe no está en los productos: está en **cómo se armó la lista**. Estas
seis se detectan sin abrir la biblioteca y aparecen en casi todas las listas.

---

## 1. Filas duplicadas

Dos filas con nombres distintos que son **la misma página**. Se detecta comparando `page_id` y
dominio de la landing. Casos vistos: un producto anotado como «chau panza» y otro como «pilates
asiático» que eran la misma oferta; dos fanpages del mismo vendedor listadas como competidores
distintos.

**Efecto:** infla el tamaño de la lista y hace creer que un nicho tiene más operadores de los que
tiene. **Cierre:** deduplicar antes de contar y decir el número real: *«22 filas → 19 anunciantes»*.

## 2. Un link que no es el de la biblioteca de la página

Dos variantes, misma consecuencia: sin `view_all_page_id=` **no se puede contar nada** — ni
arsenal, ni cohorte, ni antigüedad.

- **Link de un anuncio suelto** (`?id=…`) — apunta a un creativo, no al anunciante.
- **Link del perfil de Facebook** (`facebook.com/<handle>` o `profile.php?id=…`) — es la página
  social, no su biblioteca. Es la variante más común: el alumno copia la URL de la barra.

### Cómo se resuelve el `page_id` (procedimiento fijo)

Casi siempre se puede resolver en la misma sesión. En orden, del más barato al más caro:

1. **Si el link es `profile.php?id=<N>`, ya lo tenés**: ese `<N>` es el `page_id`. Listo.
2. **Buscar al anunciante en la biblioteca web** por su nombre de página:
   `facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&search_type=page&q=<nombre>`
   La biblioteca **no pide login**. De los resultados, copiar un **Library ID** (aparece como
   *«Library ID: 123…»* arriba de cada anuncio).
3. **Abrir ese anuncio solo** en `facebook.com/ads/library/?id=<Library ID>` y **leer el
   `view_all_page_id` de los links de la página** — la ficha del anuncio enlaza a la biblioteca
   completa del anunciante. Ese es el `page_id`.
4. **Si el nombre de página no da resultados**, buscar por una **frase textual de su creativo** o
   por su **dominio** con `search_type=keyword_unordered`, y repetir el paso 3 con lo que caiga.

⛔ **Lo que no funciona:** pasarle a `ads_library_search` el nombre de la marca como `search_terms`.
La búsqueda es por palabras sueltas dentro del texto del creativo, así que una frase devuelve miles
de anuncios ajenos. Sirve para explorar un nicho, no para encontrar una página.

Si aun así no se resuelve (página sin anuncios activos, nombre irreconocible), la fila va a **«lo
que falta»** con el pedido concreto — nunca a «descartado».

## 3. Un número que no es de ese anunciante

Si el link guardado es una **búsqueda por keyword**, el total que muestra la biblioteca es del
buscador, no del competidor. Caso real: una fila anotada con **8.400 anuncios**; la página tenía
**4**. Los 8.400 eran todos los anuncios que contenían esa palabra.

**Cierre:** el número solo vale si el link lleva `view_all_page_id=`. Si lleva `q=`, el número se
descarta y se vuelve a medir.

## 4. Filtros dentro del link que cambian la pregunta

`country=AR`, `start_date[max]=…`. Si el usuario miró un país y el auditor mide global, los
números no coinciden — **y no es error del usuario**.

Caso real: una fila anotada con 14 anuncios y medida en 47. Reproduciendo la consulta **con su
filtro de país**, el resultado fue exactamente **14**. Su número estaba bien; la comparación
estaba mal.

> ⚠️ **Antes de decir que un dato está mal, reproducir la consulta con los filtros del link.**
> Acusar y retractarse cuesta más que verificar.

## 5. Confundir volumen con validación

100, 300, 800 anuncios activos impresionan y no dicen nada por sí solos. Lo que valida es la
**cohorte 8+** (ver `medir-en-ads-library.md` §3).

Pero el reverso es igual de peligroso: **no se afirma «cohorte 8+ = 0» sin muestra completa.** Es
la afirmación que más veces salió falsa.

## 6. Columnas copiadas

«12 días» repetido en cuatro filas seguidas, o el mismo precio en toda una sección, casi siempre
es copy-paste al llenar la planilla. Se verifica sobre la fuente, no se transcribe.

---

## Cómo se redacta el diagnóstico

Va **antes** del top 6 en el informe, en tarjetas con número grande (*«3 filas duplicadas»*,
*«2 links sin página»*), y cada una nombra las filas afectadas. Tres reglas de tono:

- **Se corrige el método, no a la persona.** «Este link mide otra cosa», no «te equivocaste».
- **Cada afirmación con su evidencia** — el número que se anotó, el número que salió, y la consulta
  que los separa.
- **Lo que estaba bien también se dice.** Si un número coincidió, decirlo: confirma la lectura y
  hace creíble el resto del informe.
