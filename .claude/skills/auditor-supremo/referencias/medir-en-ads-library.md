# Medir un anunciante en Ads Library

Este archivo se lee **antes de la primera consulta**. El error que describe no se nota: devuelve
números plausibles, ordenados, con pinta de dato. Y arrastra el informe entero.

---

## 1. Cómo se comporta la tool

`ads_library_search` (conector oficial de Meta) devuelve los anuncios **ordenados por fecha de
creación, del más nuevo al más viejo**, y corta la respuesta en `limit`.

De ahí sale la única trampa que importa:

> **El anuncio más viejo de la respuesta NO es el más viejo de la página.**
> Es el más viejo *de los N que te dieron*. Con `limit: 10` sobre una página de 300 anuncios,
> estás viendo lo que subió esta mañana y concluyendo que la página nació hoy.

Parámetros que se usan:

| Parámetro | Qué poner |
|---|---|
| `page_ids` | el `view_all_page_id` del link de biblioteca |
| `countries` | **siempre**, ISO-2 del mercado que se está auditando |
| `ad_active_status` | `ACTIVE` (lo que sigue corriendo es lo que prueba algo) |
| `limit` | **50** — el máximo. Nunca menos |
| `search_terms` | solo para explorar un nicho, no para medir un anunciante |

De cada anuncio se usan tres campos: **`ad_creation_time`** (para la cohorte), el **link de
destino** (para saber si es la misma oferta) y el **`ad_snapshot_url`** (para ver el creativo y
detectar duplicados).

## 2. El procedimiento

1. Consultar con `page_ids` + `countries` + `limit: 50`.
2. Mirar **`estimated_total_count`** y compararlo con la cantidad de resultados devueltos.
   - **total ≤ 50** → viste todo. La cohorte y la antigüedad son **exactas**.
   - **total > 50** → viste los 50 más nuevos. Todo lo que cuentes es un **piso**: se escribe
     `≥ N` y se aclara «50 de X vistos».
3. **Si el total supera 50, la consulta ya no alcanza: se pasa al filtro de fechas de la biblioteca
   web (§5).** No es un plan B ni una contraverificación — es *el* método para las páginas grandes,
   y devuelve la cohorte exacta en una sola carga. Partir por país sirve solo cuando el anunciante
   corre en varios mercados y cada porción baja de 50; el filtro de fechas funciona siempre.
4. Registrar por anunciante: **cohorte 8+ / total activos, antigüedad, exacta o piso, país, oferta**.

> En la práctica las páginas se reparten así: **hasta 50 anuncios se miden con la consulta** (da
> fecha de creación ad por ad, duplicación de creativos y `ad_snapshot_url`); **arriba de 50 se
> miden con el filtro de fechas**. Las dos vías dan números exactos. Reportar un piso es el último
> recurso, no el resultado normal.

## 3. Churn y cohorte 8+

Con `ad_creation_time`, partir los activos en dos:

- **Churn** — creados hace menos de 8 días. **No prueban nada**: es la tanda de esta semana.
- **Cohorte 8+** — creados hace 8 días o más y **todavía activos**. Estos sobrevivieron. Nadie
  deja pagando ocho días lo que no vende.

**El umbral de validación se mide sobre la cohorte 8+, y sobre una sola oferta: 15 anuncios.** El
total de activos es contexto.

**Cómo se reporta (obligatorio):** siempre el par **`cohorte 8+ / total activos`**, nunca el total
solo. Si la cohorte es chica, se dice aunque el total impresione. Una página con 380 activos y 0 en
la cohorte no es un gigante: es un script quemando creativos.

Y el detalle que separa un buen candidato de uno excelente: **cohortes escalonadas**. Si los
anuncios activos se agrupan a 59, 54, 46, 41, 29, 17 y 10 días, la campaña se fue apilando mes a
mes porque cada tanda pagó. Eso no se falsifica.

### El cruce entre truncamiento y cohorte ⛔

Es donde se junta todo el peligro. Si la consulta devolvió 50 de 300 y **los 50 son de esta
semana**, lo único que sabés es que hay 250 anuncios que **no viste** — y los que no viste son
justamente **los más viejos**. La cohorte 8+ ahí no es cero: es **desconocida**.

En ese caso: partir por país hasta bajar de 50, o medirlo a mano (§5). Nunca escribir «no tiene
antigüedad».

## 4. El caso que originó esta regla

Auditando quince anunciantes con `limit: 8-12` sobre páginas de 20 a 380 anuncios, se reportó
como longevidad el anuncio más viejo de cada muestra. Once de quince mediciones salieron mal,
**todas subestimando**:

| Anunciante | Reportado | Real |
|---|---|---|
| Hijos con Carácter | «0 días, los 52 creados hoy» | **24 días**, ~24 en la cohorte |
| La Biblia del Café | 62 días | **229 días** |
| Pixelpack | 20 días | **68 días** |
| Aroma Queen | 5 días | **34 días** |
| Onna ateliê | 11 días | **33 días** |

Sobre esos números se construyó un diagnóstico entero —«cinco de esta lista son testers»— que era
un bug de medición, no un defecto del material. Lo detectó el usuario entrando a la biblioteca a
mano y viendo veinte anuncios donde el informe decía cero.

**Corolario:** la tabla del informe lleva una columna que dice si cada número es **exacto** o
**piso**. No es prolijidad: es lo que hace imposible repetir el error sin darse cuenta.

## 5. El filtro de fechas de la biblioteca

**El método de primera línea para toda página que supere los 50 anuncios**, y la forma de
comprobar cualquier número que sorprenda. La biblioteca web **no pide login**, así que se navega
directo con la URL.

El truco es que el filtro `start_date[max]` responde la pregunta exacta del umbral: *¿cuántos
anuncios activos empezaron a correr hace 8 días o más?*

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL
  &is_targeted_country=false&media_type=all&search_type=page
  &view_all_page_id=<PAGE_ID>&start_date[max]=<AAAA-MM-DD>
```

1. **Sin `start_date[max]`** → el *«~X resultados»* de arriba es el **arsenal total**.
2. **Con `start_date[max]` = hoy menos 8 días** → ese número es la **cohorte 8+**. Es el que decide.
3. **Antigüedad:** correr esa fecha hacia atrás (un mes, tres, seis) hasta que dé cero. El último
   valor con resultados marca la edad del anuncio más viejo que sigue activo. Tres o cuatro cargas
   alcanzan.
4. Anotar el país del filtro. **El número y el link tienen que responder la misma pregunta.**

> Ojo con una diferencia menor: la consulta ordena por **fecha de creación** y el filtro web por
> **fecha de inicio de entrega**. Pueden separarse por horas. Para el umbral de 8 días da igual;
> no mezclar las dos fuentes dentro de la misma fila.

Este es además el método con el que se detectó el error de §4: el usuario abrió la biblioteca,
puso el filtro y contó veinte anuncios donde el informe decía cero. **Si un número del informe no
sobrevive a esta comprobación, el que está mal es el informe.**

## 6. Checklist antes de escribir un número en el informe

- [ ] ¿La consulta fue con `limit: 50`?
- [ ] ¿Comparé contra `estimated_total_count`?
- [ ] ¿El número dice si es **exacto** o **piso**?
- [ ] ¿Está escrito como par **cohorte 8+ / total**?
- [ ] ¿El conteo y el link de biblioteca están filtrados por **el mismo país**?
- [ ] ¿La cohorte que conté es de **una sola oferta**, verificada en el embudo?
- [ ] Si voy a decir «no tiene antigüedad» o «es un tester», ¿lo estoy diciendo sobre una muestra
      **completa**? Si estaba truncada, **no lo digo**.
