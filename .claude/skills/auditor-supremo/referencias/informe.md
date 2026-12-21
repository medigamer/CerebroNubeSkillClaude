# El informe

Es la pieza que el usuario reenvía. Tiene que poder leerse sin la conversación al lado: números con
su marca de exacto o piso, links que abren solos y motivos escritos.

---

## 1. Las seis secciones, en este orden

1. **Masthead con el conteo.** Cuatro números grandes: *filas · anunciantes reales · descartados ·
   validados*. La resta entre las dos primeras ya es un hallazgo.
2. **El hallazgo que ordena la lista** — un bloque destacado, arriba de todo, con lo más importante
   que salió de la auditoría. Puede ser un patrón («cinco de estas doce son catálogos»), una
   corrección («los conteos estaban filtrados por país») o un ganador inesperado. Va primero
   porque es lo único que se lee seguro.
3. **Diagnóstico de método** — 3 a 5 tarjetas con número grande, cada una nombrando las filas
   afectadas. Sale de `trampas-de-la-lista.md`.
4. **La tabla completa** — **todas** las filas, incluidas las descartadas. Columnas: `#`, producto,
   **cohorte 8+ / activos**, antigüedad, **exacta o piso**, oferta verificada, motivo, veredicto.
   El nombre del anunciante es el link a su Ads Library. Que estén todas es lo que prueba que se
   revisó todo.
5. **El top 6** — una ficha por candidato, en este orden interno:
   hallazgo medido → **cita textual de sus hooks, en su idioma** → embudo verificado (tipo, qué
   vende, a qué precio) → advertencia si la hay → bloque «por qué se modela».
6. **Lo que queda fuera y lo que falta** — descartados con motivo, no validados con su número, y
   las filas que no se pudieron medir con **qué haría falta** para cerrarlas.

**Si el nicho se repite entre varios candidatos**, cerrar con el **veredicto de competencia**:
ENTRAR (2-6 jugadores, ninguno domina) · SUBNICHO (7+ con creativos calcados — proponer tres
subnichos concretos) · WHALE DOMINANTE (uno domina: modelarlo y lanzarlo donde haya hueco).

## 2. Los cuatro veredictos

| Chip | Cuándo |
|---|---|
| `chip whale` **Whale** | cohorte 8+ de 50 o más, o anuncios de 45-90+ días con escalonamiento |
| `chip go` **Validado** | ≥15 en cohorte 8+ sobre la misma oferta, embudo verificado, página fantasma |
| `chip hold` **No validado** | estructura sana pero no llega al umbral. Se lista con su número |
| `chip stop` **Descartado** | falla estructura, marca personal o embudo. Con motivo escrito |

Las filas que no se pudieron medir o abrir van como **sin verificar** — nunca como descartadas.

## 3. Los dos links, no uno

- **Ads Library de la página** (el arsenal completo):

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=XX&is_targeted_country=false&media_type=all&search_type=page&sort_data[direction]=desc&sort_data[mode]=total_impressions&view_all_page_id=YY
```

- **`ad_snapshot_url`** de los creativos más duplicados — muestran **un creativo** cada uno y son
  los ángulos a modelar primero. Van en la ficha de cada finalista.

Reglas:

- `XX` = ISO-2 del país. `YY` = `page_id`.
- **El país del link tiene que ser el mismo con el que se contó.** Si no, el número y el link
  cuentan historias distintas. *El par que entregás tiene que poder reproducirse abriendo el link.*
- Si la misma oferta corre en varias fanpages, **un link por fanpage**.
- En **markdown** el link va entre `<>` — `[texto](<url>)` — porque los corchetes de
  `sort_data[mode]` rompen el parseo.

### ⚠️ El informe se abre en un navegador — y lo dice él mismo

**Arriba de todo va el apartado «Cómo abrir este informe»** (`.aviso`), diciendo que se abra en
**Google Chrome** —doble clic sobre el archivo— y avisando que **dentro de un visor de vista previa
los botones de Ads Library no funcionan**.

**Por qué:** los links de Ads Library **viven en el query string** (`?...view_all_page_id=…`), y los
visores de vista previa —el de Claude, el del gestor de archivos, el de un cliente de correo— abren
el enlace recortado en el signo de pregunta. Cuando eso pasa, `facebook.com/ads/library/` sin
parámetros **no da error**: muestra su pantalla de inicio, como si el link estuviera mal armado. Las
landings no fallan porque casi nunca tienen query string, y **esa asimetría es la firma del
problema**: si fallan todos los de biblioteca y funcionan todos los de landing, no revises las URLs
—están bien—, revisá con qué se está abriendo el archivo.

> Caso real: quince accesos a la biblioteca «rotos» y siete landings sanas. Las URLs eran correctas;
> el informe se estaba mirando dentro de una vista previa. Abierto en Chrome, funcionó todo.

### Botón Y dirección escrita — obligatorio

Aun con el aviso, **todo acceso se imprime dos veces: como botón y como dirección en texto.**

- Cada `<a>` externo lleva `target="_blank" rel="noopener"`.
- **Debajo de cada grupo de botones** van sus direcciones escritas (`.urls`), no solo al final.
- El informe cierra con una sección **«Direcciones completas»** (`.dirs`): una fila por anunciante
  con su URL de biblioteca y su landing, en mono, seleccionables. Va **todo** lo enlazado en el
  documento, incluidos los `ad_snapshot_url` de los creativos.
- **No se acortan las URLs** ni se esconden detrás de un texto: se imprimen enteras. En **HTML** va tal cual en el `href`.

## 4. Formato de salida

**Un archivo `.html` guardado en disco. Siempre, y solo eso.**

- **No se publica como artifact**, no se sube a ningún lado, no se manda por link de servicio. Se
  escribe el archivo y se le pasa **la ruta** al usuario.
- Se guarda **junto a la lista que se auditó** (misma carpeta), con nombre propio y fecha:
  `auditoria-<tema>-AAAA-MM-DD.html`.
- Es **autocontenido**: todo el CSS va inline y no carga nada de afuera —ni fuentes— así que se
  abre con doble clic, sin internet, y se reenvía por mail o WhatsApp como un archivo cualquiera.

## 5. El sistema de diseño

Es el mismo de las presentaciones de clase, para que todo el material se lea como una sola cosa.
Ya está resuelto en `plantilla/informe.html`; lo que hay que respetar al editar:

- **Paleta, entera:** negro `#111111` · gris texto `#555555` · gris etiqueta `#999999` · gris línea
  `#e8e8e8` · fondo `#ffffff` · **rojo `#d92323`**. Nada más. El rojo es el único acento: números
  que importan, itálicas de título, barras de cita, puntos de las pastillas.
- **Tipografía del sistema, sin cargar fuentes.** Helvetica Neue / Helvetica / Arial para todo,
  **Georgia itálica** para los `<em>` de los títulos y las citas, **Courier New** para cifras,
  series y etiquetas de dato.
- **El gesto de la marca:** títulos en peso 800 muy ajustados (`letter-spacing:-.02em`) con **una
  palabra en `<em>`**, que sale en Georgia itálica roja. Una sola por título.
- **Un tema, blanco.** No hay modo oscuro: los colores se declaran explícitos y no dependen del
  navegador.
- **Jerarquía por línea fina, no por sombra.** Bordes de 1px en `#e8e8e8`; para destacar, invertir
  (`.caja.negra`) en vez de agregar color.
- **Todas las cifras en Courier con `tabular-nums`**, para que las columnas alineen.
- **Tablas dentro de `.tablewrap`** (`overflow-x:auto`): scrollea la tabla, nunca la página.
- **Veredictos:** `.tag-ok` negro sólido · `.tag-medio` contorno gris · `.tag-no` contorno rojo.

## 6. Antes de entregar

- [ ] ¿Están **todas** las filas originales en la tabla, incluidas las descartadas?
- [ ] ¿Cada número está como par **cohorte 8+ / total** y con su marca de exacta o piso?
- [ ] ¿Cada anunciante tiene su link, y el país del link es el país en que se midió?
- [ ] ¿Está arriba el apartado **«Cómo abrir este informe»**, diciendo que se abra en Chrome?
- [ ] ¿Están las direcciones escritas **debajo de cada grupo de botones** y en **«Direcciones
      completas»** al final?
- [ ] ¿Todos los `<a>` llevan `target="_blank" rel="noopener"`?
- [ ] ¿Cada candidato del top dice **qué vende y a qué precio**, verificado en el embudo?
- [ ] ¿Cada descarte tiene motivo escrito?
- [ ] ¿Los hooks están citados **literal y en su idioma original**?
- [ ] ¿El informe se entiende sin haber visto la conversación?
- [ ] ¿No quedó ninguna referencia al negocio de quien audita?
